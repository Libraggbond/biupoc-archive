---
title: 小猪cms未授权sql文件备份
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: ''
product: 小猪CMS
published: '2021-11-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/owWbzfYtrSQ8L2Z9Yl4VFMHQFLCoJuQIiQ4ruRbFvhm3OUwjfIRbl0Qs1tr8IPZ9awFdm6ZIZN32pw
references:
- https://www.ddpoc.com/DVB-2021-3050.html
---

# 小猪cms未授权sql文件备份

> 数据来源：[BiuPoC](https://poc.biu.life/ti/owWbzfYtrSQ8L2Z9Yl4VFMHQFLCoJuQIiQ4ruRbFvhm3OUwjfIRbl0Qs1tr8IPZ9awFdm6ZIZN32pw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：小猪CMS
- **收录日期**：2021-11-23
- **PoC 状态**：Not yet public

## 描述

小猪cms是国家高新技术企业,双软认证企业,腾讯合作技术开发商,专为客户提供微信营销系统,o2o系统,微电商系统源码程序。该系统action_export存在未授权sql文件备份，备份以后可直接下载该sql文件获取管理员数据并进入后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-3050.html
