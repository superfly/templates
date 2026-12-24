const crypto = require("crypto");

function sameText(a, b) {
  const hash = (s) => crypto.createHash("sha256").update(String(s)).digest();
  return crypto.timingSafeEqual(hash(a), hash(b));
}

const admin = { username: "admin", permissions: "*" };

module.exports = {
  flowFile: "flows.json",
  // Fly.io adds the visitor and then the app's own address to X-Forwarded-For.
  httpServerOptions: { "trust proxy": 2 },
  credentialSecret: process.env.NODE_RED_CREDENTIAL_SECRET,
  adminAuth: {
    type: "credentials",
    users: async (username) => (username === "admin" ? admin : null),
    authenticate: async (username, password) =>
      username === "admin" &&
      process.env.NODE_RED_ADMIN_PASSWORD &&
      sameText(password, process.env.NODE_RED_ADMIN_PASSWORD)
        ? admin
        : null,
  },
};
