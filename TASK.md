# Task List: Astrology Post Improvements

## Bug Fixes

- [ ] **Fix Hardcoded Test Values**
  - **File:** `Xpost/main/main.py`
  - **Issue:** The main workflow assigns `tweet_text = "Hello World"` and uses a local image path, overriding the actual AI generation logic.
  - **Fix:** Restore the connection to `postPrompt()` and `fal_client` results.

- [ ] **Fix Function Naming**
  - **File:** `Xpost/main/main.py`
  - **Issue:** Function `createİmg` uses a Turkish 'İ' character, which violates Python naming conventions (PEP 8) and can cause import issues on some systems.
  - **Fix:** Rename to `create_image` or `createImg`.

## Refactoring

- [ ] **Remove Duplicate Code**
  - **File:** `Xpost/main/main.py` vs `Xpost/workflow.py`
  - **Issue:** The logic for generating content and posting seems duplicated across multiple files.
  - **Fix:** Centralize logic in `workflow.py` and have `main.py` simply call the workflow.

- [ ] **Update SocialPulse Documentation**
  - **File:** `SocialPulse/README.md`
  - **Issue:** Currently contains the default Turborepo starter template text.
  - **Fix:** Update it to describe the specific astrology web application features.
