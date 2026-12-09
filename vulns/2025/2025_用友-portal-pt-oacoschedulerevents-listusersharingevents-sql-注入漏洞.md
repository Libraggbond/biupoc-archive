---
title: 用友 /portal/pt/oacoSchedulerEvents/listUserSharingEvents SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/yHfXHKzIHq1HiKr_NfidGnXORo3rzthUEEpteXGGsCy-v_La1_0QH9YME00UamUcZe1G44lgABPQDWuMqS_lq1rvF_xUzPIMYMw-P67TIvMWLdA7zMMc9KtjsU4ISPuyHA
references:
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://cn-sec.com/archives/2844897.html
- https://cn-sec.com/archives/2842812.html
- https://www.ddpoc.com/DVB-2024-7275.html
---

# 用友 /portal/pt/oacoSchedulerEvents/listUserSharingEvents SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/yHfXHKzIHq1HiKr_NfidGnXORo3rzthUEEpteXGGsCy-v_La1_0QH9YME00UamUcZe1G44lgABPQDWuMqS_lq1rvF_xUzPIMYMw-P67TIvMWLdA7zMMc9KtjsU4ISPuyHA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

用友NC是一款大型erp企业管理系统与电子商务平台。&nbsp;攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-oacoSchedulerEvents%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.secevery.com/toBugInfo?id=1800764622542905345
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-isAgentLimit-agent-sqli.html
- https://cn-sec.com/archives/2844897.html
- https://cn-sec.com/archives/2842812.html
- https://www.ddpoc.com/DVB-2024-7275.html
