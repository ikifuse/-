const { JSDOM } = require("jsdom");
const dom = new JSDOM(`<!DOCTYPE html><html><body></body></html>`);
global.document = dom.window.document;
global.window = dom.window;
global.navigator = { serviceWorker: { register: async () => {} } };
require("./test.js");
console.log("No top-level runtime errors.");
