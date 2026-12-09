---
title: 用友NC-Cloud /ncchr/attendstaff/getStaffInfo SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 用友
product: 用友NC-Cloud
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0ZsXFrWiVI_yC8cClX3pQIiYaiIO0HMsRr5O2c0MAk030F0Cm2YpUzXhnM2u3ep5Y7d2vG9W4ekfWBlhr1bWm7TE0_BQDSUYtaNo0d5VS7YL8fWlElQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getStaffInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137298182
---

# 用友NC-Cloud /ncchr/attendstaff/getStaffInfo SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0ZsXFrWiVI_yC8cClX3pQIiYaiIO0HMsRr5O2c0MAk030F0Cm2YpUzXhnM2u3ep5Y7d2vG9W4ekfWBlhr1bWm7TE0_BQDSUYtaNo0d5VS7YL8fWlElQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：用友NC-Cloud
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

用友NC系统是一种集成管理企业各项业务流程的信息化解决方案，涵盖财务、人力资源、供应链管理等多个方面。该漏洞存在于用友NC-Cloud的/ncchr/attendstaff/getStaffInfo接口中，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息（如管理员密码、用户个人信息），甚至可能在高权限情况下向服务器写入恶意文件，进一步获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BNC-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3getStaffInfo%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_34780861/article/details/137298182
