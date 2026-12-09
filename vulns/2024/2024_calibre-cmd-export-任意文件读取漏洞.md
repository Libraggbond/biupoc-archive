---
title: Calibre cmd export 任意文件读取漏洞
cve: ''
severity: 高危
type: Dir-traversal
vendor: calibre-ebook
product: Calibre
published: '2024-08-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LKNqvm6SYx-qX0g2MGt0okfMBm9REUYDqGPU9cCmUy0wbGv7F2NCmn02V7zKapRphZzdHxla9-OC6qb1ytD7i23Cs9t0xw
references:
- https://starlabs.sg/advisories/24/24-6781/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Calibre/Calibre%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(CVE-2024-6781).md
- https://www.hnitns.com/index.php?id=282
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html#calibre%E4%BB%BB%E6%84%8F%E6%96%87%E8%AF%BB%E6%B4%9E%E5%A4%B4-cve-2024-6781
- https://s4e.io/tools/calibre-arbitrary-file-read-cve-2024-6781
- https://mdr.skyeye.qianxin.com/forum/share/4635
- https://idocdown.com/app/articles/blogs/detail/17380
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-6781.yaml
---

# Calibre cmd export 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LKNqvm6SYx-qX0g2MGt0okfMBm9REUYDqGPU9cCmUy0wbGv7F2NCmn02V7zKapRphZzdHxla9-OC6qb1ytD7i23Cs9t0xw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dir-traversal
- **影响产品**：Calibre
- **收录日期**：2024-08-20
- **PoC 状态**：Not yet public

## 描述

Calibre存在任意文件读取漏洞，该漏洞是由于/cmd/export接口对用户的请求验证不当导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://starlabs.sg/advisories/24/24-6781/
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/Calibre/Calibre%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E(CVE-2024-6781).md
- https://www.hnitns.com/index.php?id=282
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html#calibre%E4%BB%BB%E6%84%8F%E6%96%87%E8%AF%BB%E6%B4%9E%E5%A4%B4-cve-2024-6781
- https://s4e.io/tools/calibre-arbitrary-file-read-cve-2024-6781
- https://mdr.skyeye.qianxin.com/forum/share/4635
- https://idocdown.com/app/articles/blogs/detail/17380
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/cves/2024/CVE-2024-6781.yaml
