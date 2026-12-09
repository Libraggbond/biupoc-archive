---
title: 'gcloud-gke-client-certificate-enabled: GKE Clusters With Client Certificate Authentication Enabled'
cve: ''
severity: 中危
type: ''
vendor: ''
product: gcloud gke
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-client-certificate-enabled.yaml
biupoc_url: https://poc.biu.life/ti/zY_5Inut-n-Cq65sxT-kjV-s53pQ111BJbj6JicbKZn-c_QPdTM66gtfdZHeNOhLa3VLHLUCvwM_L22X2OwQ6U8V0l6CxX9LK0zdNee-mG6ltmucyyqUqdZ4J9lohPS77G06XBabjg
references:
- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/api-server-authentication
- https://stackoverflow.com/questions/65840815/how-to-enable-client-certificate-in-google-kubernetes-engine-cluster
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-8
- https://www.binadox.com/blog/binadox-article-disable-client-certificate/
- https://orca.security/resources/blog/gke-using-certificate-based-authentication/
- https://engineering.sada.com/gke-authentication-and-authorization-between-cloud-iam-and-rbac-d54ea17721d6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-client-certificate-enabled.yaml
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.3.0_L1.audit:17830f1131929e0e990039ea7b4850fc
---

# gcloud-gke-client-certificate-enabled: GKE Clusters With Client Certificate Authentication Enabled

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zY_5Inut-n-Cq65sxT-kjV-s53pQ111BJbj6JicbKZn-c_QPdTM66gtfdZHeNOhLa3VLHLUCvwM_L22X2OwQ6U8V0l6CxX9LK0zdNee-mG6ltmucyyqUqdZ4J9lohPS77G06XBabjg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **影响产品**：gcloud gke
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Ensure that authentication using client certificates is disabled for your Google Kubernetes Engine (GKE) clusters. Client certificates require manual key rotation for authentication and are difficult to revoke. It is highly recommended to use alternative authentication methods like OpenID Connect, which is the default authentication method used by gcloud and handles token management automatically.

## PoC

```yaml
id: gcloud-gke-client-certificate-enabled

info:
  name: GKE Clusters With Client Certificate Authentication Enabled
  author: princechaddha
  severity: medium
  description: |
    Ensure that authentication using client certificates is disabled for your Google Kubernetes Engine (GKE) clusters. Client certificates require manual key rotation for authentication and are difficult to revoke. It is highly recommended to use alternative authentication methods like OpenID Connect, which is the default authentication method used by gcloud and handles token management automatically.
  impact: |
    Using client certificate authentication introduces security management challenges as certificates don't auto-rotate and are difficult to revoke, potentially leading to security risks if certificates are compromised or not properly rotated.
  remediation: |
    Re-create your clusters without client certificates using:
    gcloud container clusters create NEW_CLUSTER_NAME --no-issue-client-certificate
  reference:
    - https://cloud.google.com/kubernetes-engine/docs/how-to/hardening-your-cluster
    - https://www.trendmicro.com/cloudoneconformity/knowledge-base/gcp/GKE/disable-client-certificate.html
  tags: cloud,devops,gcp,gcloud,gke,kubernetes,security,authentication,gcp-cloud-config

flow: |
  code(1)
  for(let projectId of iterate(template.projectIds)){
    set("projectId", projectId)
    code(2)
    for(let cluster of iterate(template.clusters)){
      cluster = JSON.parse(cluster)
      set("clusterName", cluster.name)
      set("location", cluster.location)
      code(3)
    }
  }

self-contained: true

code:
  - engine:
      - sh
      - bash
    source: |
      gcloud projects list --format="json(projectId)"

    extractors:
      - type: json
        name: projectIds
        internal: true
        json:
          - '.[].projectId'

  - engine:
      - sh
      - bash
    source: |
      gcloud container clusters list --project $projectId --format="json(name,location)"

    extractors:
      - type: json
        name: clusters
        internal: true
        json:
          - '.[]'

  - engine:
      - sh
      - bash
    source: |
      gcloud container clusters describe $clusterName --location $location --project $projectId --format="value(masterAuth.clientCertificateConfig.issueClientCertificate)"

    matchers:
      - type: word
        words:
          - "True"

    extractors:
      - type: dsl
        dsl:
          - '"GKE cluster " + clusterName + " in " + location + " of project " + projectId + " has client certificate authentication enabled"'
# digest: 4b0a0048304602210087636d212af56d9476c7ea4969014543270225810903357de90d5bae207d3f43022100ef99ebca6eaf626a5d1661e3025aafa173f5e2a2fe1c44e78f53de49afce8987:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_gcloud-gke-client-certificate-enabled-gke-clusters-with-client-certificate-authentication.yaml`](../../pocs/2025/2025_gcloud-gke-client-certificate-enabled-gke-clusters-with-client-certificate-authentication.yaml)


## 参考链接

- https://docs.cloud.google.com/kubernetes-engine/docs/how-to/api-server-authentication
- https://stackoverflow.com/questions/65840815/how-to-enable-client-certificate-in-google-kubernetes-engine-cluster
- https://docs.prismacloud.io/en/enterprise-edition/policy-reference/google-cloud-policies/google-cloud-kubernetes-policies/bc-gcp-kubernetes-8
- https://www.binadox.com/blog/binadox-article-disable-client-certificate/
- https://orca.security/resources/blog/gke-using-certificate-based-authentication/
- https://engineering.sada.com/gke-authentication-and-authorization-between-cloud-iam-and-rbac-d54ea17721d6
- https://github.com/projectdiscovery/nuclei-templates/blob/main/cloud/gcp/gke/gcloud-gke-client-certificate-enabled.yaml
- https://www.tenable.com/audits/items/CIS_Google_Kubernetes_Engine_GKE_v1.3.0_L1.audit:17830f1131929e0e990039ea7b4850fc
