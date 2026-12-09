---
title: 美特CRM headimgsave存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 美特
product: 美特CRM
published: '2025-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DBPnRH1Kw33QFW3Xn74iO5-WpHxCpuAsTDjIk2Z271eQvPUr5yaz_SwPQAqLDonKjpuX7YM1btYcgpGnHnRkGZ8Wgoh_
references:
- https://cn-sec.com/archives/4718772.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.wlaqsys.com/archives/12282
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://www.tutusec.com/author/3/page/7
- https://www.ddpoc.com/DVB-2024-8418.html
---

# 美特CRM headimgsave存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DBPnRH1Kw33QFW3Xn74iO5-WpHxCpuAsTDjIk2Z271eQvPUr5yaz_SwPQAqLDonKjpuX7YM1btYcgpGnHnRkGZ8Wgoh_) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：美特CRM
- **收录日期**：2025-07-03
- **PoC 状态**：Not yet public

## 描述

美特CRM headimgsave 接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/4718772.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://www.wlaqsys.com/archives/12282
- https://mrxn.net/jswz/metasoft-mcc_login-workerid-sqli.html
- https://www.tutusec.com/author/3/page/7
- https://www.ddpoc.com/DVB-2024-8418.html
