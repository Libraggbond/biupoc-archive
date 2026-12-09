---
title: JeePlus Druid Monitor 路径存在未授权访问
cve: ''
severity: 高危
type: 未授权访问
vendor: jeeplus
product: JeePlus
published: '2023-03-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VOQw0SDEidmFXDcPi9PfjZjKSZZI3FpjU2YZSakZYOkMJFsjV33cY9oYEz25EZOWVGctWUtSHVx2XOHGvOzIPhQ-BpBpAWeWJz9tYA
references:
- https://stack.chaitin.com/vuldb/detail/8377ba34-a95f-437c-9d75-fc4527371c1d
---

# JeePlus Druid Monitor 路径存在未授权访问

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VOQw0SDEidmFXDcPi9PfjZjKSZZI3FpjU2YZSakZYOkMJFsjV33cY9oYEz25EZOWVGctWUtSHVx2XOHGvOzIPhQ-BpBpAWeWJz9tYA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：JeePlus
- **收录日期**：2023-03-13
- **PoC 状态**：Not yet public

## 描述

JeePlus是一款基于代码生成器的javaEE快速开发平台，可以帮助解决java项目中绝大部分的的重复工作，让开发者更多关注业务逻辑。 JeePlus ani版本中默认配置了druid组件（阿里巴巴开源平台上一个数据库连接池实现），但默认并未对druid做权限访问控制，造成了druid未授权访问漏洞 攻击者可以借助druid查看敏感监控数据，其中包括服务器session列表，若得到有效后台session，攻击者可以登录后台并结合其他漏洞获取webshell从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/8377ba34-a95f-437c-9d75-fc4527371c1d
