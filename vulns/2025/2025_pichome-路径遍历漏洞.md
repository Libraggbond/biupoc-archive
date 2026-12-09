---
title: Pichome 路径遍历漏洞
cve: ''
severity: 中危
type: 路径遍历
vendor: zyx0814
product: PicHome
published: '2025-03-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F8W8AuQbkVg9r35aXy8EchQ7y83O4XC5JVQYQ8UChi8TRAB59Z5iFA6O1KjzevYGSxMw
references:
- https://avd.aliyun.com/detail?id=AVD-2025-1743
- https://nvd.nist.gov/vuln/detail/CVE-2025-1743
- https://vuldb.com/?id.297831
- https://github.com/advisories/GHSA-v53m-h2x7-3m5p
- https://cve.imfht.com/detail/CVE-2025-1743
- https://pentest-tools.com/vulnerabilities-exploits/pichome-210-arbitrary-file-read_27104
- https://blog.csdn.net/2301_80350265/article/details/151995927
---

# Pichome 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8W8AuQbkVg9r35aXy8EchQ7y83O4XC5JVQYQ8UChi8TRAB59Z5iFA6O1KjzevYGSxMw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：路径遍历
- **影响产品**：PicHome
- **收录日期**：2025-03-02
- **PoC 状态**：Not yet public

## 描述

Pichome是zyx0814个人开发者的一款图片与媒体文件管理功能强大的开源网盘程序。 Pichome 2.1.0版本存在路径遍历漏洞，该漏洞源于文件/index.php?mod=textviewer的参数src会导致路径遍历。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2025-1743
- https://nvd.nist.gov/vuln/detail/CVE-2025-1743
- https://vuldb.com/?id.297831
- https://github.com/advisories/GHSA-v53m-h2x7-3m5p
- https://cve.imfht.com/detail/CVE-2025-1743
- https://pentest-tools.com/vulnerabilities-exploits/pichome-210-arbitrary-file-read_27104
- https://blog.csdn.net/2301_80350265/article/details/151995927
