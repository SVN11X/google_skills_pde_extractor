# Errata: Deploy Kubernetes Applications on Google Cloud (course_templates/663)

Checked on 2026-12-09 against the official Google Cloud and Kubernetes documentation for the gcp_pcd_fieldnotes module 07 deck.
The extracted course text in this folder is left unchanged. Each row says what the course says, the current fact and the official source.
Ids such as G13, O8 or "slide #22" point to the research notes and decks of the SVN11X/gcp_pcd_fieldnotes repository (docs/specs).

## Lab GSP100, Deploy an Application to Google Kubernetes Engine

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Task 1 sets `gcloud config set compute/region` and `compute/zone` | The quickstart passes `--location` on each command. "Prefer using this flag over the --region or --zone flags." The config properties still work as defaults | https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create-auto |
| E2 | Task 2 `gcloud container clusters create --machine-type=e2-medium --zone=ZONE lab-cluster` (zonal Standard, 3 nodes) | Quickstart: `gcloud container clusters create-auto hello-cluster --location=us-east4` (Autopilot, always regional). "Use Autopilot for most workloads." e2-medium and 3 nodes per zone are still the Standard defaults | https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster, https://docs.cloud.google.com/kubernetes-engine/docs/concepts/choose-cluster-mode, https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create |
| E3 | "at least one cluster master machine" | Control plane "managed by GKE". Master VMs stopped being created on June 22, 2015, "They are now run as a hosted service." | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/cluster-architecture, https://docs.cloud.google.com/kubernetes-engine/docs/release-notes-archive |
| E4 | Expected output `MASTER_VERSION: 1.22.8-gke.202` | Old version. The release notes of December 8, 2026 mention GKE 1.37.2-gke.1325000. Do not show the 1.22 output | https://docs.cloud.google.com/kubernetes-engine/docs/release-notes |
| E5 | Task 3 `get-credentials lab-cluster` with no location | Add `--location`. With gcloud, create-auto already writes the kubeconfig entry. Clients need gke-gcloud-auth-plugin | https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl |
| E6 | Expected output "kubeconfig entry generated for my-cluster" | The lab cluster is `lab-cluster`, so the output text is a copy error. Show the documented output with the right name or none | lab text, https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl |
| E7 | `--image=gcr.io/google-samples/hello-app:1.0`, pulled "from a Container Registry bucket" | "Container Registry is shut down as of March 18, 2025." Current image: `us-docker.pkg.dev/google-samples/containers/gke/hello-app:1.0` (Artifact Registry). Google-owned gcr.io images are now served from Artifact Registry gcr.io repositories, so the old path may still pull | https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster, https://docs.cloud.google.com/container-registry/docs/deprecations/container-registry-deprecation |
| E8 | "If you don't specify a version, GKE uses the latest version." | "If you don't specify a tag, Kubernetes assumes you mean the tag latest." and "You should avoid using the :latest tag when deploying containers in production" | https://kubernetes.io/docs/concepts/containers/images/ |
| E9 | `kubectl expose ... --port 8080`, browse `http://[EXTERNAL-IP]:8080` | `--port 80 --target-port 8080`, browse `http://EXTERNAL_IP` | https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster |
| E10 | `type="LoadBalancer"` "creates a Compute Engine load balancer" | Still said by the quickstart, more precisely "regional external passthrough Network Load Balancers" | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer |
| E11 | Output `hello-server loadBalancer ...` and `kubernetes ClusterIP 10.39.240.1 433/TCP` | Type is spelled `LoadBalancer`. `433/TCP` looks like a typo for 443 (UNVERIFIED, no doc quote found). Do not reuse this output | lab text |
| E12 | Task 5 `gcloud container clusters delete lab-cluster` only | Delete the Service first, then the cluster with `--location`. "we recommend that you delete the Services before deleting your cluster." | https://docs.cloud.google.com/kubernetes-engine/docs/how-to/deleting-a-cluster, https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster |
| E13 | "Google's 10+ years of experience" | kubernetes.io now says "over 15 years of Google's experience" | https://kubernetes.io/docs/concepts/overview/ |
| E14 | Cluster name rule "cannot be longer than 40 characters" | UNVERIFIED, no current doc sentence found. Leave it out | lab text |
Renamed or deprecated, one line each for a names translator slide: Google Container Engine to Google Kubernetes Engine (2017). Cluster master to control plane. Container Registry `gcr.io` to Artifact Registry `pkg.dev` (shut down 2025). `--zone` and `--region` to `--location` (preferred). "Private cluster" to network isolation with DNS-based or IP-based endpoints and private nodes. "Master authorized networks" to authorized networks (flags keep "master"). "No channel" deprecated, removed on June 14, 2027. gke-gcloud-auth-plugin required since Kubernetes 1.26.

## Lab GSP055, Introduction to Docker

Checked on 2026-12-10.

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Checkpoint "Publish your container image to Container Registry" (top of the page) | Same checkpoint at the end says Artifact Registry, and the task uses `pkg.dev`. Container Registry was shut down on March 18, 2025 (verified 2026-12-09), and its docs now redirect to Artifact Registry | https://docs.cloud.google.com/artifact-registry/docs/docker/troubleshoot |
| E2 | Two `docker images` layouts: `IMAGE ID DISK USAGE CONTENT SIZE EXTRA` (tasks 1, 2, 5) and `REPOSITORY TAG IMAGE ID CREATED SIZE` (cleanup) | The reference shows only `REPOSITORY TAG IMAGE ID CREATED SIZE`. The layout depends on the Docker version. Show the command, not a table | https://docs.docker.com/reference/cli/docker/image/ls/ |
| E3 | Build output starts `+] Building 0.7s` | Copy error, the line starts with `[+]` (the lab's second build log shows it) | lab text |
| E4 | "Notice in Step 2 that you are using an existing cache layer. From Step 3 and on..." | Describes the old builder's "Step N" output. "BuildKit is the default builder", whose log does not number steps that way. Teach "unchanged layers come from cache" (module 04 #63) | https://docs.docker.com/build/buildkit/ |
| E5 | `ADD . /app` | Use `COPY . /app`. "The ADD instruction is best for when you need to download a remote artifact as part of your build." | https://docs.docker.com/build/building/best-practices/ |
| E6 | Base image node `lts` (build log `node:lts`) | Moving tag. "you can pin the image version to a specific digest." Say it in notes, keep the lab's image on lab slides | best-practices URL |
| E7 | Task 5 step 2 "Run the command to tag node-app:0.2", then runs `docker build -t REGION-docker.pkg.dev/...` | That is a rebuild under a new name. The docs tag with `docker tag SOURCE TARGET`, no rebuild | https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling |
| E8 | Creates `my-repository` in the console, then "Run the following command to create an Artifact Registry repository" with gcloud | Do one or the other. "For each repository location in a project, repository names must be unique", so the second create fails | https://docs.cloud.google.com/artifact-registry/docs/repositories/create-repos |
| E9 | Empty placeholders: "choose the location: ." and "remove the child images (of ) before" | Lab variables not rendered in the course text. Say "la región que te da el laboratorio" | lab text |
| E10 | Doc links `engine/reference/builder/#known-issues-run`, `engine/reference/commandline/inspect`, `.../exec`, `engine/userguide` | 301 to `reference/dockerfile`, `reference/cli/docker/inspect/`, `reference/cli/docker/container/exec/`, `engine/daemon/` | curl check 2026-12-10 |
| E11 | `docker inspect` sample `"Created": "2017-08-07T22:57:49..."` | Old sample, harmless. Do not reuse it as current output | lab text |
| E12 | Note under the Dockerfile: "official Docker image for node version long term support (lts)" | Fine as is. Contrast with E6 in notes | lab text |

Renamed or deprecated, for the names translator (chapter 2 `c02-names-translator` already lists Container Registry to Artifact Registry, so only recall): Container Registry `gcr.io` to Artifact Registry `pkg.dev`. Old builder "Step N/M" output to BuildKit.

## Lab GSP021, Orchestrating the Cloud with Kubernetes

Checked on 2026-12-10.

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | `gcloud config set compute/zone` and `gcloud container clusters create io --zone ZONE` (zonal Standard) | `gcloud container clusters create-auto io --location=us-central1`. Autopilot is recommended and always regional. Same as GSP100 E1, E2 | https://docs.cloud.google.com/kubernetes-engine/docs/deploy-app-cluster |
| E2 | "run the gcloud container clusters get-credentials io command" (no location) | Add `--location`. Same as GSP100 E5 | https://docs.cloud.google.com/kubernetes-engine/docs/how-to/cluster-access-for-kubectl |
| E3 | Checkpoints "Create Monolith pods and service" and "Allow traffic to the monolith service on the exposed nodeport" | The lab now uses `fortune-app` and `secure-fortune`. `services/monolith.yaml` is a leftover copy of `services/fortune-app.yaml` | lab text, lab bucket |
| E4 | "an easy to use workflow out of the box using the kubectl run and expose commands" | The lab used `kubectl create deployment`. `kubectl run` "Create and run a particular image in a pod." Deployments via `kubectl run` ended before 1.18 | https://kubernetes.io/docs/reference/kubectl/generated/kubectl_run/, https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ |
| E5 | `nginx:1.27.0` (Task 2, `secure-fortune`, `frontend`) | 1.27 is a 2024 mainline branch. nginx.org lists stable 1.30.9 and mainline 1.31.11 today. Docker Hub tags `1.30` and `stable` exist (checked 2026-12-10) | https://nginx.org/en/download.html |
| E6 | "Volumes are data disks that live as long as the Pods live" | Only ephemeral volume types. "persistent volumes exist beyond the lifetime of any individual Pod." | https://kubernetes.io/docs/concepts/storage/volumes/ |
| E7 | "there is one IP Address per Pod" | "Each Pod is assigned a unique IP address for each address family." (one IPv4 and one IPv6 in dual-stack) | https://kubernetes.io/docs/concepts/workloads/pods/ |
| E8 | "Pods are allocated a private IP address and cannot be reached outside the cluster" | In VPC-native clusters (the default) Pod IPs "are natively routable within the cluster's VPC network". Not from the internet | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/alias-ips |
| E9 | "Explore the secure fortune-app service configuration file" then `cat pods/secure-fortune.yaml` | It is a Pod manifest with two containers and Secret and ConfigMap volumes, not a Service | lab bucket |
| E10 | "Pods ... can be stopped or started for many reasons, like failed liveness or readiness checks" | Liveness restarts the container. A failing readiness probe removes the Pod's IP from the Service EndpointSlices, it does not stop the Pod | https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/ |
| E11 | "Currently there are three types" of Service | Four `type` values (ClusterIP, NodePort, LoadBalancer, ExternalName). GKE docs: "There are five types of Services" (adds Headless) | https://kubernetes.io/docs/concepts/services-networking/service/, https://docs.cloud.google.com/kubernetes-engine/docs/how-to/exposing-apps |
| E12 | "NodePort gives each node in the cluster an externally accessible IP" | NodePort "Exposes the Service on each Node's IP at a static port". It assigns no IP. Private nodes have no external IP | k8s service URL, exposing-apps |
| E13 | LoadBalancer "forwards traffic from the Service to Nodes within it" | In GKE it is a regional external passthrough Network Load Balancer. In Autopilot, Dataplane V2 (Cilium) then delivers to Pods | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service-load-balancer, https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dataplane-v2 |
| E14 | "you choose a port so that health checks are easier to configure later on" | No health check is configured later in this version. The probes of the old monolith version were removed | lab bucket, github.com/googlecodelabs/orchestrate-with-kubernetes |
| E15 | `gcloud compute firewall-rules create allow-fortune-nodeport --allow tcp:31000`, never deleted | Still needed (GKE creates no rule for NodePort). Defaults open it from `0.0.0.0/0` to all instances of the `default` network. Delete it with `gcloud compute firewall-rules delete` | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/firewall-rules, https://docs.cloud.google.com/sdk/gcloud/reference/compute/firewall-rules/create |
| E16 | `gcloud compute instances list` to get a node IP | GKE how-to: `kubectl get nodes --output wide`, works for "an existing Autopilot or Standard cluster" | exposing-apps |
| E17 | `kubectl describe services fortune-app \| grep Endpoints` | "the Endpoints API is now officially deprecated" (1.33). Check `kubectl get endpointslices -l kubernetes.io/service-name=fortune-app` | https://kubernetes.io/blog/2025/04/24/endpoints-deprecation/, https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/ |
| E18 | `kubectl get pods -l "app=fortune-app"`: "you have a Pod running with the fortune-app label" | Two Pods match, `fortune-app` and `secure-fortune` both carry `app: fortune-app` | lab bucket |
| E19 | `ping -c 3 google.com` inside the container | On Autopilot "Autopilot drops the CAP_NET_RAW Linux capability for all containers." "The ping command might fail" | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-security |
| E20 | `kubectl create -f` for every object | Imperative object configuration. Production uses `kubectl apply -f` (declarative). Chapter 2 slide #22 promised it here | https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ |
| E21 | fortune-app Pod with only `limits` cpu 0.2, memory 20Mi | Autopilot copies limits into requests, then raises requests below the minimum (52 MiB or 512 MiB memory) and fixes the CPU:memory ratio | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/autopilot-resource-requests |
| E22 | `kubectl create secret generic tls-certs --from-file tls/` mounts all four files, including `ca-key.pem`, into nginx | Lab-only shortcut. Docs: "Restrict Secret access to specific containers." A cert plus key fits the `kubernetes.io/tls` type (`kubectl create secret tls`) | https://kubernetes.io/docs/concepts/configuration/secret/ |
| E23 | Link "Kubernetes Engine" to `cloud.google.com/container-engine` | Old product name, renamed in 2017 (chapter 2 O8) | chapter 2 brief |
| E24 | "Replica Sets" | ReplicaSet, one word, as the API kind | https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/ |

Names translator additions for chapter 3: Endpoints to EndpointSlice (1.33). `kubectl run` for Deployments to `kubectl create deployment`. `kubectl create -f` to `kubectl apply -f` in production. Monolith to fortune-app in the lab.

## Lab GSP318, Deploy Kubernetes Applications on Google Cloud (challenge lab)

Checked on 2026-12-10.

| # | Course says | Current fact | URL |
|---|---|---|---|
| E1 | Checkpoint "Push the Docker image in the Google Container Repository" | No product has that name. The task pushes to Artifact Registry. Container Registry was shut down on March 18, 2025 (verified 2026-12-09) | https://docs.cloud.google.com/artifact-registry/docs/docker/troubleshoot |
| E2 | Task 2 "Add `&` to the end of the command to cause the container to run in the background." | `&` runs the docker client as a shell job. Docker's way is `-d`: "starts a container as a background process that doesn't occupy your terminal window." | https://docs.docker.com/reference/cli/docker/container/run/ , https://www.gnu.org/software/bash/manual/html_node/Lists.html |
| E3 | Task 4 "Get the Kubernetes credentials using  zone" | Pass the zone with `--location`: "Prefer using this flag over the --region or --zone flags." | https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/get-credentials |
| E4 | `FROM golang:1.10` | Released 2018-02-16, long out of support. Keep it in the lab (GOPATH project with no go.mod, and the checker). In your own projects use a supported Go with go.mod and a multi-stage build (module 04 #62) | https://go.dev/doc/devel/release , https://go.dev/ref/mod |
| E5 | Task 1 "This will install the script you will use to help check your progress." | The script also turns on `set -x`, exports `ZONE`, sets `compute/zone`, clones a repository, creates the zonal Standard cluster `valkyrie-dev` and gets its credentials (G1) | lab file `gs://spls/gsp318/script.sh` |
| E6 | Task 4 "check and replace some placeholder values" | The placeholder is `IMAGE_HERE`, in two containers. Both must change | lab file `k8s/deployment.yaml` |
| E7 | Task 4 "Create the deployments from the deployment.yaml and service.yaml files" | One Deployment and one Service. Declarative `kubectl apply -f` is the current advice, `kubectl create -f` also works once | https://kubernetes.io/docs/concepts/overview/working-with-objects/object-management/ |
| E8 | Task 4 "Kubernetes Engine > Gateways, Services & Ingress" | The GKE console doc calls the page "Services". `kubectl get service valkyrie-dev` gives EXTERNAL-IP from the terminal | https://docs.cloud.google.com/kubernetes-engine/docs/concepts/dashboards |
| E9 | "Your know that Kurt" and "Before you create the deployments, Make sure" | Typos: "You know", lowercase "make" | lab text |
| E10 | Blank values: "a Docker image called  with the tag .", "a repository named  in Artifact Registry", "the  region", "using  zone" | Lab instance values, not in the extraction. Slides use IMAGE, TAG, REPOSITORY, REGION, ZONE | lab text |
| E11 | Re-tag link `cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling#tag` | Redirects to docs.cloud.google.com | https://docs.cloud.google.com/artifact-registry/docs/docker/pushing-and-pulling |
| E12 | Script creates the cluster with `gcloud container clusters create` and a `compute/zone` default, no `--location` | Lab infrastructure, not a learner step. Note only. Current docs pass `--location` | https://docs.cloud.google.com/sdk/gcloud/reference/container/clusters/create |
| E13 | `deployment.yaml` sets limits but no requests | Not an error: requests copy the limits (G13). Note only, ties to chapter 2 `c02-default-requests` | https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/ |
