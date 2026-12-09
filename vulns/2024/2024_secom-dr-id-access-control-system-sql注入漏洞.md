---
title: SECOM Dr.ID Access Control System SQL注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: SECOM Dr.ID Access Control System
published: '2024-08-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/eBZMRmKunmWc4FnS_SSoTK0M5LpPjgZ3YQuXwNTGu7PgGmCl3NCod_fdxEQNnAqSVJrGPb5ICCYam_0V2soA3JQyLKFtHvRs3ok
references:
- https://lis.mcut.edu.tw/p/404-1013-68339.php?Lang=en
- https://github.com/advisories/GHSA-rj56-mm47-cqp3
- https://www.twcert.org.tw/en/cp-139-3318-89f76-2.html
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=2030
- https://stack.chaitin.com/vuldb/detail/9eac5fc1-cc9c-4108-a06d-f0f26cece0b2
- https://avd.aliyun.com/detail?id=AVD-2024-7731
- https://cc.nkust.edu.tw/p/405-1025-82783,c9642.php
- https://cnc.nptu.edu.tw/p/406-1007-173996,r1042.php?Lang=zh-tw
- https://www.twcert.org.tw/en/cp-139-8006-036f5-2.html
- https://bbs.antiy.cn/thread-208444-1-1.html
- https://radicalnotion.ai/vendor/secom
---

# SECOM Dr.ID Access Control System SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/eBZMRmKunmWc4FnS_SSoTK0M5LpPjgZ3YQuXwNTGu7PgGmCl3NCod_fdxEQNnAqSVJrGPb5ICCYam_0V2soA3JQyLKFtHvRs3ok) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：SECOM Dr.ID Access Control System
- **收录日期**：2024-08-17
- **PoC 状态**：Not yet public

## 描述

SECOM Dr.ID Access Control System是中国中保（SECOM）公司的一个访问控制系统。 SECOM Dr.ID Access Control System 3.5.0.0.0.5之前版本存在SQL注入漏洞，该漏洞源于存在未正确验证特定页面参数，允许未经身份验证的远程攻击者注入SQL命令来读取、修改和删除数据库内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://lis.mcut.edu.tw/p/404-1013-68339.php?Lang=en
- https://github.com/advisories/GHSA-rj56-mm47-cqp3
- https://www.twcert.org.tw/en/cp-139-3318-89f76-2.html
- https://www.nsfocus.net/index.php?act=sec_bug&type_id=&os=&keyword=&page=2030
- https://stack.chaitin.com/vuldb/detail/9eac5fc1-cc9c-4108-a06d-f0f26cece0b2
- https://avd.aliyun.com/detail?id=AVD-2024-7731
- https://cc.nkust.edu.tw/p/405-1025-82783,c9642.php
- https://cnc.nptu.edu.tw/p/406-1007-173996,r1042.php?Lang=zh-tw
- https://www.twcert.org.tw/en/cp-139-8006-036f5-2.html
- https://bbs.antiy.cn/thread-208444-1-1.html
- https://radicalnotion.ai/vendor/secom
