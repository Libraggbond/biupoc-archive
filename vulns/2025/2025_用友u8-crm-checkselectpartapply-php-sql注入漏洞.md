---
title: 用友U8 CRM checkselectpartapply.php SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 CRM
published: '2025-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nt32Zc-dMf7-61nEjQ1I3XehYsg3GQU4zDYZPOoLKIMDOh37om9fzRDuYuBstuqhbbhANk0i0skndX0QtA8_-8m6oqur6P17RWWhO03R
references:
- https://www.gm7.org/archives/30679
- https://ddpoc.com/DVB-2025-9763.html
- https://security.zone.ci/secarticles/wx/486183.html
- https://cn-sec.com/archives/4912700.html
- https://cn-sec.com/archives/tag/checkselectpartapply-php
- https://www.xtcaq.com/nd.jsp?id=9446
- https://www.gm7.org/archives/32576
- https://www.oa22.cn/mis/bbs/showapp.asp?id=32790
- https://security.zone.ci/secarticles/wx/486184.html
- https://ddpoc.com/news.html
---

# 用友U8 CRM checkselectpartapply.php SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nt32Zc-dMf7-61nEjQ1I3XehYsg3GQU4zDYZPOoLKIMDOh37om9fzRDuYuBstuqhbbhANk0i0skndX0QtA8_-8m6oqur6P17RWWhO03R) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 CRM
- **收录日期**：2025-07-26
- **PoC 状态**：Not yet public

## 描述

用友 U8 CRM客户关系管理系统 checkselectpartapply.php文件存在SQL注入漏洞，未经身份验证的攻击者通过漏洞执行任意SQL语句，调用xp_cmdshell写入后门文件，执行任意代码，从而获取到服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.gm7.org/archives/30679
- https://ddpoc.com/DVB-2025-9763.html
- https://security.zone.ci/secarticles/wx/486183.html
- https://cn-sec.com/archives/4912700.html
- https://cn-sec.com/archives/tag/checkselectpartapply-php
- https://www.xtcaq.com/nd.jsp?id=9446
- https://www.gm7.org/archives/32576
- https://www.oa22.cn/mis/bbs/showapp.asp?id=32790
- https://security.zone.ci/secarticles/wx/486184.html
- https://ddpoc.com/news.html
