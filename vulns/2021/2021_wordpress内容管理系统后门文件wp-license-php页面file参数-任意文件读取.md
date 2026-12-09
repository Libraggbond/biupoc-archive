---
title: wordpress内容管理系统后门文件wp-license.php页面file参数-任意文件读取
cve: ''
severity: 低危
type: 任意文件读取
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/9s0tpTa9QfFCnF5cztpbMq4fmKA-dZf2E_HzEPyPena3f5W67F063h-x2A-voEn2NtyBvFPZ9sX8b_rUZ4oNkS8cFtyZCrqRcNp4NKUM8WZj_smnjcSAUgbKb_CKU2bowQf0CnuKQtal5voRhs2njiY
references:
- https://www.ddpoc.com/DVB-2021-1706.html
---

# wordpress内容管理系统后门文件wp-license.php页面file参数-任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/9s0tpTa9QfFCnF5cztpbMq4fmKA-dZf2E_HzEPyPena3f5W67F063h-x2A-voEn2NtyBvFPZ9sX8b_rUZ4oNkS8cFtyZCrqRcNp4NKUM8WZj_smnjcSAUgbKb_CKU2bowQf0CnuKQtal5voRhs2njiY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：任意文件读取
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress内容管理系统后门文件 【漏洞描述】在wordpress内容管理系统的根目录下的wp-license.php页面中的file参数，由于没有对/..等敏感字符进行过滤，导致攻击者在未授权的情况下，通过输入文件绝对路径，就可以进行任意文件读取（有权限要求），严重危害服务器安全。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1706.html
