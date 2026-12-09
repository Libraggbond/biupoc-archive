---
title: 通达OA 2017 /setting/keywords/index sql注入
cve: ''
severity: 高危
type: sql注入
vendor: 通达
product: 通达OA
published: '2022-01-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dPPLK8rmRN0AvvaE0hLgcrvr8WdFzLeI31MijqRzsUKZ7JYyy3zx6qqXMl4sH7v7M6ODoI1F41FuLKkP0Vsn4r7VAtFslWB7
references:
- https://www.ddpoc.com/DVB-2022-3239.html
---

# 通达OA 2017 /setting/keywords/index sql注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dPPLK8rmRN0AvvaE0hLgcrvr8WdFzLeI31MijqRzsUKZ7JYyy3zx6qqXMl4sH7v7M6ODoI1F41FuLKkP0Vsn4r7VAtFslWB7) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：sql注入
- **影响产品**：通达OA
- **收录日期**：2022-01-12
- **PoC 状态**：Not yet public

## 描述

通达OA是由北京通达信科科技有限公司研发的一款通用型OA产品，涵盖了个人事务、行政办公、流程审批、知识管理、人力资源管理、组织机构管理等企业信息化管理功能。通达OA/setting/keywords/index存在SQL注入，可以获取敏感信息，并且可以注入得到已经登录用户的cookie值，配合文件上传漏洞，直接可以上传shell

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3239.html
