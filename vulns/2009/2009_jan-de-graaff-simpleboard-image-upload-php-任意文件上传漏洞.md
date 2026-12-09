---
title: Jan_De_Graaff SimpleBoard 'image_upload.php'任意文件上传漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: SimpleBoard
published: '2009-05-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/epFE54uIuVTKv7ehv4oZ9JE05m0OmJqZ549NAineA3mg_W5LxNCYPIoUfWKGfYho8itL4mFOYlDww51hqgMhuP2n4Y_tSrYQ0th43vZL_7_zGtV1ZcfG7rNWm5B_n_k
references:
- https://www.exploit-db.com/exploits/6868
- https://nvd.nist.gov/vuln/detail/CVE-2008-6814
- https://github.com/advisories/GHSA-jp39-57p8-4mrp
- https://cve.yack.one/products/jan-de-graaff:com-simpleboard
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46223
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2008-6814
- https://www.vfocus.net/art/20081030/4065.html
- https://www.exploit-db.com/exploits/1994
---

# Jan_De_Graaff SimpleBoard 'image_upload.php'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/epFE54uIuVTKv7ehv4oZ9JE05m0OmJqZ549NAineA3mg_W5LxNCYPIoUfWKGfYho8itL4mFOYlDww51hqgMhuP2n4Y_tSrYQ0th43vZL_7_zGtV1ZcfG7rNWm5B_n_k) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：SimpleBoard
- **收录日期**：2009-05-28
- **PoC 状态**：Not yet public

## 描述

Simpleboard是Mambo and Joomla!开源CMS系统的一个论坛组件。 Mambo SimpleBoard (com_simpleboard)组件1.0.1版本及其早期版本的image_upload.php中存在无限制文件上传漏洞。远程攻击者通过上传一个具有可执行扩展名的文件并借助一个对components/com_simpleboard/的文件直接请求来读取该文件从而，执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.exploit-db.com/exploits/6868
- https://nvd.nist.gov/vuln/detail/CVE-2008-6814
- https://github.com/advisories/GHSA-jp39-57p8-4mrp
- https://cve.yack.one/products/jan-de-graaff:com-simpleboard
- https://exchange.xforce.ibmcloud.com/vulnerabilities/46223
- https://www.vicarius.io/vsociety/vulnerabilities/cve-2008-6814
- https://www.vfocus.net/art/20081030/4065.html
- https://www.exploit-db.com/exploits/1994
