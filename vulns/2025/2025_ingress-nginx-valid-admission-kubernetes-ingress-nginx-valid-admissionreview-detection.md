---
title: 'ingress-nginx-valid-admission: Kubernetes Ingress-Nginx Valid AdmissionReview - Detection'
cve: ''
severity: ''
type: ''
vendor: nginx
product: ingress-nginx
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ingress-nginx-valid-admission.yaml
biupoc_url: https://poc.biu.life/ti/h9MdPkEhA5vPsnb7UAeSbdMAJa1C3LWmAQtVaajLVDQ3Xgvgywm0tR5-4acCf5ufQ1hJGaectqb6xE0jSAxwaHpYkNmLj-Fr062q6nFEiYY7hjpRJ84MWQmcjMQwggVt
references:
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://projectdiscovery.io/blog/ingressnightmare-unauth-rce-in-ingress-nginx
- https://www.wiz.io/blog/ingress-nginx-kubernetes-vulnerabilities
- https://kubernetes.github.io/ingress-nginx/how-it-works/
- https://github.com/kubernetes/kubernetes/issues/131009
- https://www.tenable.com/plugins/nessus/233422
- https://cve.imfht.com/poc_detail/aa9656e0ad20670197b52a4eb2665a65873b6f19
- https://stackoverflow.com/questions/68385378/ingress-nginx-controller-admission-what-does-it-do-why-is-it-there
- https://www.armosec.io/blog/kubernetes-ingress-nginx-critical-vulnerabilities/
- https://blog.detectify.com/product-updates/security-update-publicly-exposed-ingress-nginx-admission/
---

# ingress-nginx-valid-admission: Kubernetes Ingress-Nginx Valid AdmissionReview - Detection

> 数据来源：[BiuPoC](https://poc.biu.life/ti/h9MdPkEhA5vPsnb7UAeSbdMAJa1C3LWmAQtVaajLVDQ3Xgvgywm0tR5-4acCf5ufQ1hJGaectqb6xE0jSAxwaHpYkNmLj-Fr062q6nFEiYY7hjpRJ84MWQmcjMQwggVt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **影响产品**：ingress-nginx
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Sends a valid minimal AdmissionReview JSON to reliably detect Kubernetes Ingress-Nginx Admission webhook endpoints.

## PoC

```yaml
id: ingress-nginx-valid-admission

info:
  name: Kubernetes Ingress-Nginx Valid AdmissionReview - Detection
  author: burso
  severity: unknown
  description: |
    Sends a valid minimal AdmissionReview JSON to reliably detect Kubernetes Ingress-Nginx Admission webhook endpoints.
  metadata:
    verified: true
    max-request: 1
    shodan-query: ssl:"ingress-nginx" port:8443
  tags: tech,kubernetes,ingress,nginx,k8s,vuln

variables:
  string: "{{to_lower(rand_base(5))}}"

http:
  - raw:
      - |
        POST /validate HTTP/1.1
        Host: {{Hostname}}
        Content-Type: application/json

        {
          "kind": "AdmissionReview",
          "apiVersion": "admission.k8s.io/v1",
          "request": {
            "uid": "{{string}}",
            "kind": {
              "group": "networking.k8s.io",
              "version": "v1",
              "kind": "Ingress"
            },
            "operation": "CREATE",
            "object": {
              "metadata": {
                "name": "test-{{string}}",
                "namespace": "default"
              },
              "spec": {
                "rules": [
                  {
                    "host": "example.com",
                    "http": {
                      "paths": []
                    }
                  }
                ]
              }
            }
          }
        }

    matchers:
      - type: dsl
        dsl:
          - 'status_code == 200'
          - 'contains(content_type, "application/json")'
          - 'contains_all(body, "AdmissionReview", "test-{{string}}")'
        condition: and
# digest: 4a0a00473045022100bca20c7e179cbb8163c54bb3b45fdfb326776485ec49557139d89190c317aa9302203392cc565fc3f5b6f96d8ef8c1ca30964c51f242d16d71315802ada3ce845fee:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_ingress-nginx-valid-admission-kubernetes-ingress-nginx-valid-admissionreview-detection.yaml`](../../pocs/2025/2025_ingress-nginx-valid-admission-kubernetes-ingress-nginx-valid-admissionreview-detection.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/http/misconfiguration/ingress-nginx-valid-admission.yaml
- https://github.com/projectdiscovery/nuclei-templates/releases
- https://projectdiscovery.io/blog/ingressnightmare-unauth-rce-in-ingress-nginx
- https://www.wiz.io/blog/ingress-nginx-kubernetes-vulnerabilities
- https://kubernetes.github.io/ingress-nginx/how-it-works/
- https://github.com/kubernetes/kubernetes/issues/131009
- https://www.tenable.com/plugins/nessus/233422
- https://cve.imfht.com/poc_detail/aa9656e0ad20670197b52a4eb2665a65873b6f19
- https://stackoverflow.com/questions/68385378/ingress-nginx-controller-admission-what-does-it-do-why-is-it-there
- https://www.armosec.io/blog/kubernetes-ingress-nginx-critical-vulnerabilities/
- https://blog.detectify.com/product-updates/security-update-publicly-exposed-ingress-nginx-admission/
