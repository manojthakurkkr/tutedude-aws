const express = require("express");
const app = express();

//config
app.set("view engine", "ejs");
app.set("views", "./views");
app.use(express.static("public"));
require("dotenv").config();

BACKEND_URL = process.env.BACKEND_URL;

app.get("/", (req, res) => {
  res.render("index", { apiUrl: process.env.BACKEND_URL });
});

app.listen(process.env.PORT, (req, res) => {
  console.log(`server is start on port:${process.env.PORT}`);
});
