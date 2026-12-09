---
title: DoceboLMS任意文件上传漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: DoceboLMS
published: '2005-12-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SkO6MVBlhVfJemQ8G-kia7oZ_GWPtqG3LY5NYSIPiZQ7P7l9vRi0KIZlYnqDT2P_UbPzHcnlEt7NVd0D
references:
- https://www.exploit-db.com/exploits/45858
- https://nvd.nist.gov/vuln/detail/CVE-2005-4094
- https://cve.imfht.com/detail/CVE-2005-4094
- https://www.tinextacyber.com/security-advisory-docebo-community-edition-4-0-5-cve-2022-31361-cve-2022-31362/
- https://www.exploit-db.com/exploits/18224
- https://app.opencve.io/cve/?vendor=docebo
- https://cve.imfht.com/intel/496606?lang=en
- https://stack.watch/product/docebo/
---

# DoceboLMS任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SkO6MVBlhVfJemQ8G-kia7oZ_GWPtqG3LY5NYSIPiZQ7P7l9vRi0KIZlYnqDT2P_UbPzHcnlEt7NVd0D) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：DoceboLMS
- **收录日期**：2005-12-08
- **PoC 状态**：Not yet public

## 描述

DoceboLMS 2.0.4的fckeditor2rc2加载项中的connector.php存在任意文件上传漏洞，远程攻击者可以使用FileUpload命令上传看似图像但包含PHP脚本的文件，以此来执行任意PHP。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/45858
- https://nvd.nist.gov/vuln/detail/CVE-2005-4094
- https://cve.imfht.com/detail/CVE-2005-4094
- https://www.tinextacyber.com/security-advisory-docebo-community-edition-4-0-5-cve-2022-31361-cve-2022-31362/
- https://www.exploit-db.com/exploits/18224
- https://app.opencve.io/cve/?vendor=docebo
- https://cve.imfht.com/intel/496606?lang=en
- https://stack.watch/product/docebo/
