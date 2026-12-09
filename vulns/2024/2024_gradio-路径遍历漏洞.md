---
title: gradio 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: gradio
product: Gradio
published: '2024-04-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lQ4lx_2lFXc8R_F8DHws2pBY2KzOyfhSlgpMSCh6Hh_V3W2GkoO20ptDDtjzNyhwrdU
references:
- https://www.sentinelone.com/vulnerability-database/cve-2024-0964/
- https://nvd.nist.gov/vuln/detail/cve-2026-28414
- https://horizon3.ai/attack-research/disclosures/exploiting-file-read-vulnerabilities-in-gradio-to-steal-secrets-from-hugging-face-spaces/
- https://security.snyk.io/vuln/SNYK-PYTHON-GRADIO-8349640
- https://github.com/gradio-app/gradio/security/advisories/GHSA-39mp-8hj3-5c49
- https://github.com/gradio-app/gradio/security/advisories/GHSA-3qqg-pgqq-3695
- https://github.com/advisories/GHSA-g9cj-cfpp-4g2x
- https://cve.imfht.com/detail/CVE-2024-1728
- https://www.nsfocus.net/vulndb/117419
- https://www.oscs1024.com/hd/MPS-0ouj-c3fy
- https://avd.aliyun.com/detail?id=AVD-2024-10707
- https://www.anquanke.com/post/id/303570
---

# gradio 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lQ4lx_2lFXc8R_F8DHws2pBY2KzOyfhSlgpMSCh6Hh_V3W2GkoO20ptDDtjzNyhwrdU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：Gradio
- **收录日期**：2024-04-12
- **PoC 状态**：Not yet public

## 描述

Gradio是一个开源 Python 库，是通过友好的 Web 界面演示机器学习模型的方法。 gradio存在路径遍历漏洞，该漏洞源于对用户提供的输入验证不正确。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.sentinelone.com/vulnerability-database/cve-2024-0964/
- https://nvd.nist.gov/vuln/detail/cve-2026-28414
- https://horizon3.ai/attack-research/disclosures/exploiting-file-read-vulnerabilities-in-gradio-to-steal-secrets-from-hugging-face-spaces/
- https://security.snyk.io/vuln/SNYK-PYTHON-GRADIO-8349640
- https://github.com/gradio-app/gradio/security/advisories/GHSA-39mp-8hj3-5c49
- https://github.com/gradio-app/gradio/security/advisories/GHSA-3qqg-pgqq-3695
- https://github.com/advisories/GHSA-g9cj-cfpp-4g2x
- https://cve.imfht.com/detail/CVE-2024-1728
- https://www.nsfocus.net/vulndb/117419
- https://www.oscs1024.com/hd/MPS-0ouj-c3fy
- https://avd.aliyun.com/detail?id=AVD-2024-10707
- https://www.anquanke.com/post/id/303570
