---
title: 'kubernetes-fake-certificate: Kubernetes Fake Ingress Certificate - Detect'
cve: ''
severity: 低危
type: ''
vendor: ''
product: Kubernetes
published: '2025-08-01'
poc: Public
language: yaml
source: https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/kubernetes-fake-certificate.yaml
biupoc_url: https://poc.biu.life/ti/mQPaYZ0nj2hr4_fF0bJ6hRgzgUV9z6sIMBf0AoBG2r-JOsK1hrUPZ7LGqIe4_-_acHszZn5NMkhN8CH1HKSAZZ8OxTVnm3Q4Q3OhUI3gvw
references:
- https://github.com/kubernetes/ingress-nginx/issues/8414
- https://www.ecosmob.com/blog/kubernetes-ingress-controller-fake-certificate-fix/
- https://stackoverflow.com/questions/71127151/ssl-certificate-added-but-shows-kubernetes-ingress-controller-fake-certificate
- https://learn.microsoft.com/en-us/answers/questions/1333899/kubernetes-nginx-ingress-doesnt-send-the-right-cer
- https://www.dell.com/support/kbdoc/en-us/000202167/powerflex-manager-after-restore-browser-shows-kubernetes-ingress-controller-fake-certificate-for-ui
- https://medium.com/@bibhup_mishra/replace-ingress-controller-fake-certificate-42b8fd020e02
- https://discuss.kubernetes.io/t/nginx-bouncing-me-back-and-forth-although-i-have-only-one-back-end-tls-related-question/27550
- https://www.infiniroot.com/blog/1337/rancher-kubernetes-ingress-controller-fake-certificate-expire-monitoring-renew
- https://discuss.hashicorp.com/t/kubernetes-fake-certificate-used-for-web-interface-on-helm-deployment-with-ingress/24821
- https://www.koskila.net/how-to-replace-the-default-fake-acme-certificate-for-kubernetes-aks/
---

# kubernetes-fake-certificate: Kubernetes Fake Ingress Certificate - Detect

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mQPaYZ0nj2hr4_fF0bJ6hRgzgUV9z6sIMBf0AoBG2r-JOsK1hrUPZ7LGqIe4_-_acHszZn5NMkhN8CH1HKSAZZ8OxTVnm3Q4Q3OhUI3gvw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **影响产品**：Kubernetes
- **收录日期**：2025-08-01
- **PoC 状态**：Public

## 描述

Kubernetes Fake Ingress Certificate is a feature in Kubernetes that allows users to create and use fake or self-signed SSL/TLS certificates for testing purposes without having to obtain a real SSL/TLS certificate from a trusted Certificate Authority (CA).

## PoC

```yaml
id: kubernetes-fake-certificate

info:
  name: Kubernetes Fake Ingress Certificate - Detect
  author: kchason
  severity: low
  description: |
    Kubernetes Fake Ingress Certificate is a feature in Kubernetes that allows users to create and use fake or self-signed SSL/TLS certificates for testing purposes without having to obtain a real SSL/TLS certificate from a trusted Certificate Authority (CA).
  remediation: Purchase or generate a proper SSL certificate for this service.
  reference:
    - https://snyk.io/blog/setting-up-ssl-tls-for-kubernetes-ingress/
  metadata:
    verified: true
    max-request: 1
    shodan-query: ssl:"Kubernetes Ingress Controller Fake Certificate"
  tags: ssl,tls,kubernetes,self-signed,vuln
ssl:
  - address: "{{Host}}:{{Port}}"
    matchers:
      - type: dsl
        dsl:
          - 'subject_cn == "Kubernetes Ingress Controller Fake Certificate"'
          - 'issuer_cn == "Kubernetes Ingress Controller Fake Certificate"'
        condition: or

    extractors:
      - type: dsl
        dsl:
          - '"Issuer: " + issuer_cn'
# digest: 490a0046304402201211fbddb309f4e3a4a66a57abf74295a4837e33885e053b51ec82cf57ab958102206fcea3746263e36436cff69bda661b069ee660257bb7e1c9499c483799082c09:922c64590222798bb761d5b6d8e72950
```

独立文件：[`pocs/2025/2025_kubernetes-fake-certificate-kubernetes-fake-ingress-certificate-detect.yaml`](../../pocs/2025/2025_kubernetes-fake-certificate-kubernetes-fake-ingress-certificate-detect.yaml)


## 参考链接

- 来源：https://github.com/projectdiscovery/nuclei-templates/blob/main/ssl/kubernetes-fake-certificate.yaml
- https://github.com/kubernetes/ingress-nginx/issues/8414
- https://www.ecosmob.com/blog/kubernetes-ingress-controller-fake-certificate-fix/
- https://stackoverflow.com/questions/71127151/ssl-certificate-added-but-shows-kubernetes-ingress-controller-fake-certificate
- https://learn.microsoft.com/en-us/answers/questions/1333899/kubernetes-nginx-ingress-doesnt-send-the-right-cer
- https://www.dell.com/support/kbdoc/en-us/000202167/powerflex-manager-after-restore-browser-shows-kubernetes-ingress-controller-fake-certificate-for-ui
- https://medium.com/@bibhup_mishra/replace-ingress-controller-fake-certificate-42b8fd020e02
- https://discuss.kubernetes.io/t/nginx-bouncing-me-back-and-forth-although-i-have-only-one-back-end-tls-related-question/27550
- https://www.infiniroot.com/blog/1337/rancher-kubernetes-ingress-controller-fake-certificate-expire-monitoring-renew
- https://discuss.hashicorp.com/t/kubernetes-fake-certificate-used-for-web-interface-on-helm-deployment-with-ingress/24821
- https://www.koskila.net/how-to-replace-the-default-fake-acme-certificate-for-kubernetes-aks/
