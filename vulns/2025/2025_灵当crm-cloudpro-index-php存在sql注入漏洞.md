---
title: 灵当CRM cloudpro/index.php存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 灵当
product: 灵当CRM
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/68ERzPmbdHoV69eZs7Ju78abA234vMcl0Fx2U7RGxav879ebDMyxFD6zKqTCVulfoVvqidrtRGiuHxVk7Li7J5hzCF9GAfJtkaAnVw
references:
- https://www.wlaqsys.com/archives/12499
- https://ddpoc.com/DVB-2025-9203.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gravity.vd.wiki/list/bec/
- https://www.wlaqsys.com/archives/author/wlacs/page/10
- https://cn-sec.com/archives/3184395.html
- https://github.com/keai714/CRM-index.php-SQL
---

# 灵当CRM cloudpro/index.php存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/68ERzPmbdHoV69eZs7Ju78abA234vMcl0Fx2U7RGxav879ebDMyxFD6zKqTCVulfoVvqidrtRGiuHxVk7Li7J5hzCF9GAfJtkaAnVw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：灵当CRM
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

灵当CRM cloudpro/index.php接口存在SQL注入漏洞,未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息(例如，管理员后台密码、站点的用户个人信息)之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wlaqsys.com/archives/12499
- https://ddpoc.com/DVB-2025-9203.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://gravity.vd.wiki/list/bec/
- https://www.wlaqsys.com/archives/author/wlacs/page/10
- https://cn-sec.com/archives/3184395.html
- https://github.com/keai714/CRM-index.php-SQL
