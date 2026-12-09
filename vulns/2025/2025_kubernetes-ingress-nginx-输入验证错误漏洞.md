---
title: Kubernetes ingress-nginx 输入验证错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: nginx
product: Gin
published: '2025-03-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/K1KM5HShYYV9uYyv5AlX0E20yy7R6n00VKI9nboG6vEFLKTGRfiRfZ24QykM8OrRE7wdVVwZuaeIYJEATuctntmEDljg0_Qy_tr2MA
references:
- https://www.knowsafe.com/ti/info/0/994753
- https://cve.imfht.com/poc_detail/8a1cab56ef4e0697a71ae4ebedca0c1b5125802b?lang=en
- https://docs.ksyun.com/documents/44267
- https://www.cnvd.org.cn/patchInfo/show/672816
- https://www.nsfocus.net/vulndb/118333
- https://help.aliyun.com/zh/ack/product-overview/security-advisory-for-cve-2025-1097-cve-2025-1098-cve-2025-1974-cve-2025-24513-and-cve-2025-24514
- https://www.knowsafe.com/ti/info/0/994746
- https://chinese.opswat.com/blog/ingressnightmare-cve-2025-1974-remote-code-execution-vulnerability-remediation
- https://g7shot.com/posts/k8s/ingressnightmare-cve-2025-1974/
- https://www.knowsafe.com/ti/info/0/994764
- https://support.huaweicloud.com/bulletin-cce/cce_bulletin_0121.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-1097
- https://github.com/advisories/GHSA-823x-fv5p-h7hw
- https://www.runzero.com/blog/k8s-ingress-nginx-controller/
- https://www.sysdig.com/blog/detecting-cve-2026-3288-cve-2026-24512-ingress-nginx-configuration-injection-vulnerabilities-for-kubernetes
- https://nvd.nist.gov/vuln/detail/CVE-2026-3288
- https://discuss.kubernetes.io/t/security-advisory-cve-2026-3288-ingress-nginx-rewrite-target-nginx-configuration-injection/34289
---

# Kubernetes ingress-nginx 输入验证错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/K1KM5HShYYV9uYyv5AlX0E20yy7R6n00VKI9nboG6vEFLKTGRfiRfZ24QykM8OrRE7wdVVwZuaeIYJEATuctntmEDljg0_Qy_tr2MA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Gin
- **收录日期**：2025-03-26
- **PoC 状态**：Not yet public

## 描述

漏洞源于 Ingress NGINX Controller 的准入控制器在处理 Ingress 对象时，未对用户输入进行充分验证和清理。攻击者通过向准入控制器发送恶意的 AdmissionReview 请求，可以注入任意 NGINX 配置指令，并在配置验证阶段（使用 nginx -t）触发代码执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.knowsafe.com/ti/info/0/994753
- https://cve.imfht.com/poc_detail/8a1cab56ef4e0697a71ae4ebedca0c1b5125802b?lang=en
- https://docs.ksyun.com/documents/44267
- https://www.cnvd.org.cn/patchInfo/show/672816
- https://www.nsfocus.net/vulndb/118333
- https://help.aliyun.com/zh/ack/product-overview/security-advisory-for-cve-2025-1097-cve-2025-1098-cve-2025-1974-cve-2025-24513-and-cve-2025-24514
- https://www.knowsafe.com/ti/info/0/994746
- https://chinese.opswat.com/blog/ingressnightmare-cve-2025-1974-remote-code-execution-vulnerability-remediation
- https://g7shot.com/posts/k8s/ingressnightmare-cve-2025-1974/
- https://www.knowsafe.com/ti/info/0/994764
- https://support.huaweicloud.com/bulletin-cce/cce_bulletin_0121.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-1097
- https://github.com/advisories/GHSA-823x-fv5p-h7hw
- https://www.runzero.com/blog/k8s-ingress-nginx-controller/
- https://www.sysdig.com/blog/detecting-cve-2026-3288-cve-2026-24512-ingress-nginx-configuration-injection-vulnerabilities-for-kubernetes
- https://nvd.nist.gov/vuln/detail/CVE-2026-3288
- https://discuss.kubernetes.io/t/security-advisory-cve-2026-3288-ingress-nginx-rewrite-target-nginx-configuration-injection/34289
