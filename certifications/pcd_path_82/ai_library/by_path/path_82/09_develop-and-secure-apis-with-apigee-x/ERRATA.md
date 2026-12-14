# Errata: Develop and Secure APIs with Apigee X (course_templates/714)

Checked on 2026-12-14 against the official Google Cloud and Apigee documentation for the gcp_pcd_fieldnotes module 09 deck.
The extracted course text in this folder is left unchanged. Each row says what the course says, the current fact and the official source.
Ids such as G13, O8 or "slide #22" point to the research notes and decks of the SVN11X/gcp_pcd_fieldnotes repository (docs/specs).

## Module overview and every lab

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Title and every lab say "Apigee X" | Docs pages say "This page applies to Apigee and Apigee hybrid", the product page says "Apigee". Release notes still label entries "Apigee X". Apigee Edge is the older product with separate docs | https://docs.cloud.google.com/apigee/docs/api-platform/get-started/what-apigee, https://docs.cloud.google.com/apigee/docs/release-notes |

## Lab GSP294, Explore APIs in Google Cloud

| # | Course says | Current fact | URL |
|---|---|---|---|
| E2 | Task 2 enables the "Google Fitness API" | "The Google Fit APIs, including the Google Fit REST API, will be deprecated in 2026." No new sign-ups since May 1, 2024. Use the Cloud Storage JSON API as the example | https://developers.google.com/fit |
| E3 | "API keys are secret tokens that usually come in the form of an encrypted string" | "A standard API key doesn't authenticate a principal." Apigee: keys "work better as unique app identifiers, rather than security tokens." | https://docs.cloud.google.com/docs/authentication/api-keys, https://docs.cloud.google.com/apigee/docs/api-platform/security/api-keys |
| E4 | "API keys give developers access to all of an API's functionality" | "Unrestricted API keys are insecure." The console and gcloud now require "at least one API restriction to create an API key." | https://docs.cloud.google.com/docs/authentication/api-keys |
| E5 | values.json `"storageClass": "multi_regional"` | Multi-Regional is a legacy class: "you should use Standard storage instead." Use `"STANDARD"` | https://docs.cloud.google.com/storage/docs/storage-classes |
| E6 | Sample output shows `"uniformBucketLevelAccess": {"enabled": false}` | "Generally, using uniform bucket-level access is recommended". The docs JSON example enables it | https://docs.cloud.google.com/storage/docs/uniform-bucket-level-access, https://docs.cloud.google.com/storage/docs/creating-buckets |
| E7 | Token from the OAuth 2.0 Playground with scope `devstorage.full_control`, then curl to `https://www.googleapis.com/storage/v1/b` | Docs use `-H "Authorization: Bearer $(gcloud auth print-access-token)"` and the host `storage.googleapis.com` for create and upload | https://docs.cloud.google.com/storage/docs/creating-buckets, https://docs.cloud.google.com/storage/docs/uploading-objects |
| E8 | Link to `https://curl.haxx.se/` | The address answers 301 to `https://curl.se/` | https://curl.se/ |

## Lab GSP842, Modernizing Applications with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E9 | Checkpoint "Enables the Cloud Run API and creates the App Engine app" | The lab's own script creates a Firestore in Native mode database, no App Engine app | (course text, task 1) |
| E10 | "A project can host a single Firestore database" | "You can create multiple Firestore databases per project." | https://docs.cloud.google.com/firestore/native/docs/manage-databases |
| E11 | "The script builds and deploys the simplebank-grpc service" | Every following command uses the `simplebank-rest` service | (course text, task 1) |
| E12 | "the number of instances in the Cloud Run cluster" | Cloud Run has services and instances, no cluster. Max instances are set "for your Cloud Run service" | https://docs.cloud.google.com/run/docs/configuring/max-instances |
| E13 | Service URLs like `https://simplebank-rest-zce6j3rjwq-uw.a.run.app` | Cloud Run also assigns `https://SERVICE_NAME-PROJECT_NUMBER.REGION.run.app`, "given priority when displayed" | https://docs.cloud.google.com/run/docs/triggering/https-request |
| E14 | `curl -k https://eval.example.com/...` from a test VM | Fine for the lab only: each instance "exposes an HTTPS endpoint via self-signed certificate". Clients on the internet reach Apigee through an external Application Load Balancer | https://docs.cloud.google.com/apigee/docs/api-platform/get-started/compare-apigee-products, https://docs.cloud.google.com/apigee/docs/api-platform/architecture/overview |
| E15 | `gcloud alpha services api-keys create ... --api-target=service=geocoding_backend` | GA command `gcloud services api-keys create --api-target=service=SERVICE` | https://docs.cloud.google.com/sdk/gcloud/reference/services/api-keys/create |
| E16 | ServiceCallout to Geocoding v3 `maps.googleapis.com/maps/api/geocode/json` | "Version 4 of the Geocoding API is generally available." v3 reverse geocoding users "should migrate to the v4 Reverse geocode" method. Keep v3 for the lab, say it once | https://developers.google.com/maps/documentation/geocoding/geocoding-v4-migrate |
| E17 | LookupCache and PopulateCache with `<CacheResource>AddressesCache</CacheResource>` | "A shared cache is included by default", to use it "omit the <CacheResource> element". A name that does not exist fails deployment (`InvalidCacheResourceReference`) | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/lookup-cache-policy |
| E18 | PC-StoreAddress `<ExpirySettings><TimeoutInSec>3600</TimeoutInSec>` | `TimeoutInSeconds` "replaces the now-deprecated TimeoutInSec element." | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/populate-cache-policy |

## Lab GSP843, Publishing APIs with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E19 | "the full access API product for your retail API" | The API in the lab is the SimpleBank API (`bank-v1`), not a retail API | (course text, task 2) |
| E20 | Default quota is "a maximum of 2 (Allow) requests per 1 (Interval) month (TimeUnit)" | The XML above it says `<TimeUnit>hour</TimeUnit>`, so 2 requests per hour | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy |
| E21 | `curl https://storage.googleapis.com/spls/shared/firestore-simplebank-data/dev-portal/simplebank-spec.yaml +%s) --output ~/simplebank-spec.yaml` | Broken shell line, a `?$(date ` fragment was lost. Drop ` +%s)` and keep the URL and `--output` | (course text, task 6) |
| E22 | "Enroll in beta for team and audience management features" | The docs call it Preview: "you must enroll in the Preview release of the audience management feature." | https://docs.cloud.google.com/apigee/docs/api-platform/publish/portal/portal-audience |

## Lab GSP844, Securing APIs with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E23 | "/** indicates that any request matching the base path will be allowed" | "/**" covers "all subpaths of the base path ... (but not the base path)". "/" covers the base path and all subpaths | https://docs.cloud.google.com/apigee/docs/api-platform/publish/create-api-products |
| E24 | Task 6 adds a SpikeArrest policy "that will use the API product quota configuration" | SpikeArrest uses its own `<Rate>`. Product quotas are read by the Quota policy with `UseQuotaConfigInAPIProduct`. "Use Quota to enforce business contracts" | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy, https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/quota-policy |
| E25 | SA-LimitTokenRate `<UseEffectiveCount>false</UseEffectiveCount>` (token bucket) | "not supported for any Apigee organizations or for Apigee hybrid organizations running production workloads." "Apigee organizations should set this element to true." | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/spike-arrest-policy |
| E26 | "lick **Deploy** then **Confirm**" | Typo for "Click" | (course text, task 7) |

## Lab GSP845, Using Google Cloud Services with Apigee X

| # | Course says | Current fact | URL |
|---|---|---|---|
| E27 | "You might choose to create a Cloud Function" | Cloud Functions is now Cloud Run functions (recall deck 03) | https://docs.cloud.google.com/api-gateway/docs/about-api-gateway |
| E28 | Checkpoint "Create the service account and assign roles" | The text says `apigee-gc-service-access` "has already been pre-provisioned", the learner only checks it | (course text, task 1) |

## Lab GSP363, Develop and Secure APIs with Apigee X: Challenge Lab

| # | Course says | Current fact | URL |
|---|---|---|---|
| E29 | AssignVariable snippets close with `<AssignVariable>` | The closing tag is `</AssignVariable>` | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy |
| E30 | Item 6 shows `<Set>` inside `<AssignVariable>` | `<AssignVariable>` takes Name, PropertySetRef, Ref, ResourceURL, Template or Value. `<Set>` is a direct child of `<AssignMessage>` | https://docs.cloud.google.com/apigee/docs/api-platform/reference/policies/assign-message-policy |
| E31 | "Do not add authorization, CORS, or a quota using the Common Policies page of the proxy wizard" | The create-proxy page lists Template, Proxy details and an optional Deploy step for "Reverse proxy (Most common)", no Common Policies page | https://docs.cloud.google.com/apigee/docs/api-platform/develop/ui-create-proxy |
| E32 | "using the service account you just created" | Item 2 says the `apigee-proxy` account is "pre-created", the learner only grants it a role | (course text, task 1) |

## Renamed or deprecated names

Apigee X to Apigee (course and release notes keep "Apigee X"). Trace to Debug, Debug v1 off since January 20, 2026. Apigee Classic UI to the Apigee UI in the Cloud console (November 2, 2025). Cloud Functions to Cloud Run functions. API Creator role to API Admin. ESP to ESPv2 for new Endpoints users. reCAPTCHA Enterprise to reCAPTCHA in Google Cloud Fraud Defense. `TimeoutInSec` to `TimeoutInSeconds`. `gcloud alpha services api-keys` to `gcloud services api-keys`. Multi-Regional storage to Standard. Google Fit APIs deprecated in 2026. Geocoding API v3 to v4.
