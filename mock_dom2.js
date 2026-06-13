const { JSDOM } = require("jsdom");
const dom = new JSDOM(`<!DOCTYPE html>
<html>
<body>
<div id="dev-log"></div>
<div id="slides-master-container"></div>
<select id="primary-lang-select"><option value="en">EN</option></select>
<div id="notice-scroll-box"></div>
<div id="notice-reveal-area"></div>
<input type="checkbox" id="notice-checkbox">
<button id="notice-submit-btn"></button>
<button class="start-btn"></button>
<div id="global-notice-modal"></div>
<button id="global-home-btn"></button>
<div id="global-controls-bar"></div>
<div id="global-slide-indicator"></div>
<button id="prev-slide-btn"></button>
<button id="next-slide-btn"></button>
</body>
</html>`);
global.document = dom.window.document;
global.window = dom.window;
global.navigator = { serviceWorker: { register: async () => {} } };
global.fetch = async () => ({ ok: true, json: async () => ({}) });

require("./test.js");

// Trigger DOMContentLoaded manually
const event = dom.window.document.createEvent('Event');
event.initEvent('DOMContentLoaded', true, true);
dom.window.document.dispatchEvent(event);

setTimeout(() => {
    console.log("Mock completed successfully.");
    console.log("Log entries:", dom.window.document.getElementById("dev-log").innerHTML);
}, 500);

