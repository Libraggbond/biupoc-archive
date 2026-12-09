---
title: wordpress插件ajax_counter.php-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: wordpress
product: WordPress
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6Z8DY50pLz42yia0xjiAZLPECxP8-EKWH2YUFp472PEUIbIouqh-MBlxMB9TH2Zd1AwT6WULEndhSV_WQCdD-ZT1
references:
- https://www.ddpoc.com/DVB-2021-1689.html
---

# wordpress插件ajax_counter.php-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6Z8DY50pLz42yia0xjiAZLPECxP8-EKWH2YUFp472PEUIbIouqh-MBlxMB9TH2Zd1AwT6WULEndhSV_WQCdD-ZT1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：WordPress
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wordpress插件 【漏洞描述】wordpress插件的/wp-content/plugins/like-dislike-counter-for-posts-pages-and-comments/ajax_counter.php文件post_id参数存在sql注入，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1689.html
