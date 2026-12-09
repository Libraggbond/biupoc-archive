---
title: 欧奥PicHome index.php存在任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: 欧奥PicHome
published: '2025-08-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BFIM4nW99tXWnYCgHOgPZlgGVdJIqOD6lzYxps2GDP7iTOhon_kfptF3DW3DHI_T5JZh11018iYSqxcsOddGbGhAQBTtA1kdhiWIuam_mgI
references:
- https://www.ddpoc.com/DVB-2025-9992.html
- https://www.ddpoc.com/DVB-2025-8965.html
- https://github.com/projectdiscovery/nuclei-templates/issues/11863
- https://pentest-tools.com/vulnerabilities-exploits/pichome-210-arbitrary-file-read_27104
- https://vuldb.com/?id.297831
---

# 欧奥PicHome index.php存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BFIM4nW99tXWnYCgHOgPZlgGVdJIqOD6lzYxps2GDP7iTOhon_kfptF3DW3DHI_T5JZh11018iYSqxcsOddGbGhAQBTtA1kdhiWIuam_mgI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：欧奥PicHome
- **收录日期**：2025-08-23
- **PoC 状态**：Not yet public

## 描述

欧澳PicHome textviewer存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件(如数据库配置文件、系统配置文件)、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9992.html
- https://www.ddpoc.com/DVB-2025-8965.html
- https://github.com/projectdiscovery/nuclei-templates/issues/11863
- https://pentest-tools.com/vulnerabilities-exploits/pichome-210-arbitrary-file-read_27104
- https://vuldb.com/?id.297831
