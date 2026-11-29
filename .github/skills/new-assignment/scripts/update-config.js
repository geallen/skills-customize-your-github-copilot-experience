const fs = require("fs");
const path = require("path");

const [id, title, description, requestedDueDate] = process.argv.slice(2);
const configPath = path.resolve(__dirname, "../../../../config.json");
const config = JSON.parse(fs.readFileSync(configPath, "utf8"));

if (!id || !title || !description) {
  console.error(
    'Usage: node .github/skills/new-assignment/scripts/update-config.js <id> "<title>" "<description>" [due-date]',
  );
  process.exit(1);
}

if (requestedDueDate && !/^\d{4}-\d{2}-\d{2}$/.test(requestedDueDate)) {
  console.error("Due date must use YYYY-MM-DD format.");
  process.exit(1);
}

const dueDate =
  requestedDueDate || new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString().split("T")[0];
const assignment = config.assignments.find((entry) => entry.id === id);

if (assignment) {
  Object.assign(assignment, { title, description, path: `assignments/${id}`, dueDate });
} else {
  config.assignments.push({ id, title, description, path: `assignments/${id}`, dueDate });
}

fs.writeFileSync(configPath, JSON.stringify(config, null, 2) + "\n");
console.log(`Added "${title}" (due ${dueDate})`);