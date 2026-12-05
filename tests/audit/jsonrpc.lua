-- Standalone Lua 5.1 regression tests for the legacy JSON-RPC handler.
local input, output
luci = {
  util = {
    split = function(s)
      local parts = {}
      for part in s:gmatch("[^.]+") do parts[#parts+1] = part end
      return parts
    end,
    copcall = pcall
  },
  ltn12 = { pump = { all = function() return true end } },
  json = {
    null = {},
    Decoder = function() return { sink = function() return function() end end, get = function() return input end } end,
    Encoder = function(value) output = value; return { source = function() return value end } end
  }
}
package.loaded["luci.json"] = luci.json
dofile("modules/luci-mod-rpc/luasrc/jsonrpc.lua")
local rpc = luci.jsonrpc
local handlers = { nested = { check = function() return false end }, scalar = 7 }
assert(rpc.resolve(handlers, "nested.check") == handlers.nested.check)
assert(rpc.resolve(handlers, "scalar.check") == nil)
assert(rpc.resolve(handlers, "missing.check") == nil)
assert(rpc.resolve(handlers, "missing.check.extra") == nil)
assert(rpc.proxy(function() return false end) == false)
assert(rpc.reply(nil, 1, false).result == false)
for _, value in ipairs({false, 42, "invalid"}) do
  input = value
  rpc.handle(handlers, function() end)
  assert(output.error.code == -32600)
end
input = {jsonrpc="2.0", id=1, method="nested.check", params={}}
rpc.handle(handlers, function() end)
assert(output.result == false and output.id == 1)
print("JSON-RPC regression checks passed")
