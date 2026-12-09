---
title: ChuanhuChatGPT 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: ''
product: ChuanhuChatGPT
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/QJsTwG-2kSBiCDYG-f303MgG2YVIBev26bGrkyosMkVaiOe2yu5Z4b3apwdvX1TAFH2ff5jr3yTezQ
references:
- https://www.nsfocus.net/vulndb/103299
- https://www.nsfocus.net/vulndb/104633
- https://nvd.nist.gov/vuln/detail/cve-2024-3234
- https://nvd.nist.gov/vuln/detail/CVE-2024-5982
- https://www.anquanke.com/post/id/297298
- https://www.51cto.com/article/800507.html
- https://huntr.com/repos/gaizhenbiao/chuanhuchatgpt
- https://github.com/advisories/GHSA-p6jm-98c6-m9x8
- https://www.sentinelone.com/vulnerability-database/cve-2024-3234/
---

# ChuanhuChatGPT 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/QJsTwG-2kSBiCDYG-f303MgG2YVIBev26bGrkyosMkVaiOe2yu5Z4b3apwdvX1TAFH2ff5jr3yTezQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：ChuanhuChatGPT
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

ChuanhuChatGPT是为ChatGPT/ChatGLM/LLaMA/StableLM/MOSS等多种LLM提供了一个轻快好用的Web图形界面。 ChuanhuChatGPT 存在路径遍历漏洞，该漏洞源于使用了过时的 gradio 组件而容易受到路径遍历攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.nsfocus.net/vulndb/103299
- https://www.nsfocus.net/vulndb/104633
- https://nvd.nist.gov/vuln/detail/cve-2024-3234
- https://nvd.nist.gov/vuln/detail/CVE-2024-5982
- https://www.anquanke.com/post/id/297298
- https://www.51cto.com/article/800507.html
- https://huntr.com/repos/gaizhenbiao/chuanhuchatgpt
- https://github.com/advisories/GHSA-p6jm-98c6-m9x8
- https://www.sentinelone.com/vulnerability-database/cve-2024-3234/
