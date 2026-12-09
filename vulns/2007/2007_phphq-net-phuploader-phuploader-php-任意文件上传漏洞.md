---
title: phphq.Net phUploader 'phUploader.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: phUploader
published: '2007-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/skGAKrtWlzZuxwxskO53S_qko28XLNoADhchoKoiyPAJirkBVS_ub02daO8oJaGp2UlCHI6MqkKXTfbYRhRoiyVwt9MR5_RET7yRnVlEpA
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-4527
- https://www.exploit-db.com/exploits/10574
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2007-4527
---

# phphq.Net phUploader 'phUploader.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/skGAKrtWlzZuxwxskO53S_qko28XLNoADhchoKoiyPAJirkBVS_ub02daO8oJaGp2UlCHI6MqkKXTfbYRhRoiyVwt9MR5_RET7yRnVlEpA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：phUploader
- **收录日期**：2007-08-25
- **PoC 状态**：Not yet public

## 描述

phphq.Net phUploader 1.2版本的phUploader.php中存在不限制文件上传漏洞。远程攻击者可以借助未明向量，上传并执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-4527
- https://www.exploit-db.com/exploits/10574
- https://www.incibe.es/en/incibe-cert/early-warning/vulnerabilities/cve-2007-4527
