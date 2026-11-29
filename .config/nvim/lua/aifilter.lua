-- AI as a plain Unix filter (Mischa van den Burg's "fabric query" trick, with `ai`).
--   <leader>aa   send the current line (visual: the selection) to `ai`, replace it with the answer
--   <leader>al   the same with the local model (`ai -l`): nothing leaves the laptop
-- In notes under ~/notes/60_life/self both keys use the local model.
-- It is just :.!ai, so `u` undoes it. Docs: ~/notes/00_inbox/ai-tools-setup.md, ~/notes/70_reference/linux/neovim-setup.md
local M = {}

local function cmd(localonly)
  local path = vim.api.nvim_buf_get_name(0)
  if localonly or path:find("/notes/60_life/self/", 1, true) then return "ai -l" end
  return "ai"
end

function M.setup()
  vim.keymap.set("n", "<leader>aa", function() vim.cmd(".!" .. cmd(false)) end, { desc = "AI: answer replaces line" })
  vim.keymap.set("n", "<leader>al", function() vim.cmd(".!" .. cmd(true)) end, { desc = "AI (local): answer replaces line" })
  vim.keymap.set("x", "<leader>aa", function() return ":!" .. cmd(false) .. "<CR>" end, { expr = true, desc = "AI: answer replaces selection" })
  vim.keymap.set("x", "<leader>al", function() return ":!" .. cmd(true) .. "<CR>" end, { expr = true, desc = "AI (local): answer replaces selection" })
end

return M
