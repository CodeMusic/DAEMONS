-- T-621: THE WIRE's host in mGBA (a spike; docs/wire-spike.md). Load it with mGBA 0.11's --script, or with
-- Tools > Scripting... in 0.10. It listens on 127.0.0.1:8891 for tools/wire_bridge.py, and while the bridge is
-- connected it:
--   - writes the heartbeat "WIRE" into gDaemonsWire.host every frame, so the game knows someone is listening;
--   - sees the game ask (gDaemonsWire.state == WIRE_ASKED) and tells the bridge who and where: ASK seq speaker group num;
--   - answers the bridge's READ addr len with MEM hex (any context the bridge wants out of RAM);
--   - writes the bridge's SAY seq hex into gStringVar4 and sets WIRE_ANSWERED, or FAIL seq sets WIRE_FAILED.
-- With no bridge connected it writes nothing, and the game says its written line at once -- as on a cartridge.
--
-- The addresses come from the bridge (HELLO wire str4), which reads them out of the .elf it was given: they move with
-- every build. Since T-631 gDaemonsWire is the unused footer of gSaveDataBuffer in every build, release included.

local PORT = 8891
local MAGIC = 0x45524957
local ASKED, ANSWERED, FAILED = 1, 2, 3

local server, client, buf = nil, nil, ""
local wire, str4 = nil, nil
local lastAsk = -1

local function log(s) console:log("wire: " .. s) end

local function send(line)
  if client then client:send(line .. "\n") end
end

local function hex(s)
  return (s:gsub(".", function(c) return string.format("%02X", c:byte()) end))
end

local function handle(line)
  local cmd, a, b = line:match("^(%u+)%s*(%S*)%s*(%S*)")
  if cmd == "HELLO" then
    wire, str4 = tonumber(a), tonumber(b)
    lastAsk = -1
    log(string.format("bridge says gDaemonsWire 0x%08X, gStringVar4 0x%08X", wire, str4))
    send("OK")
  elseif cmd == "READ" then
    send("MEM " .. hex(emu:readRange(tonumber(a), tonumber(b))))
  elseif cmd == "SAY" and wire then
    local i = 0
    for byte in b:gmatch("%x%x") do
      emu:write8(str4 + i, tonumber(byte, 16)); i = i + 1
      if i >= 999 then break end
    end
    emu:write8(str4 + i, 0xFF)                       -- EOS, whatever the bridge sent
    emu:write8(wire + 4, ANSWERED)                   -- the text first, then the state
    log("said ask " .. a .. " (" .. i .. " bytes)")
  elseif cmd == "FAIL" and wire then
    emu:write8(wire + 4, FAILED)
    log("ask " .. a .. " failed: the written line")
  end
end

local function received()
  if not client then return end
  while true do
    local chunk, err = client:receive(4096)
    if chunk then
      buf = buf .. chunk
      while true do
        local nl = buf:find("\n", 1, true)
        if not nl then break end
        local line = buf:sub(1, nl - 1); buf = buf:sub(nl + 1)
        local ok, e = pcall(handle, line)
        if not ok then log("error: " .. tostring(e)) end
      end
    else
      if err ~= socket.ERRORS.AGAIN then
        log("bridge gone"); client:close(); client, wire, buf = nil, nil, ""
      end
      return
    end
  end
end

local function accept()
  local s = server:accept()
  if not s then return end
  if client then client:close() end
  client, buf, wire = s, "", nil
  client:add("received", received)
  client:add("error", function() log("bridge error"); client = nil; wire = nil end)
  log("bridge connected")
end

server = socket.bind("127.0.0.1", PORT)
if not server then log("could not bind port " .. PORT) else
  server:listen(); server:add("received", accept)
  log("listening on 127.0.0.1:" .. PORT)
end

WIRE_CALLBACK = callbacks:add("frame", function()
  if server then pcall(function() server:poll() end) end
  if client then pcall(function() client:poll() end) end
  if not (client and wire) then return end
  emu:write32(wire, MAGIC)
  if emu:read8(wire + 4) == ASKED then
    local seq = emu:read16(wire + 8)
    if seq ~= lastAsk then
      lastAsk = seq
      send(string.format("ASK %d %d %d %d", seq, emu:read8(wire + 5), emu:read8(wire + 6), emu:read8(wire + 7)))
    end
  end
end)
