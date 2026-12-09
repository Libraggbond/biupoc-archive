---
title: 四信视频监控管理系统 /mgrcter/usermgr/user/Login.action 权限绕过漏洞
cve: ''
severity: 高危
type: 鉴权绕过
vendor: ''
product: 四信视频监控管理系统
published: '2024-11-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZL-51DOEMs1FvvMbIcNIaHp7BIMpRDhaqhBi534YZyvK030iJ2oXwaiQsENvxvGH31nJhPNG5D43mOouD8YmMD4aPagoQzS80GYa046EcySFHNaF-U6v8T_2513fjRA-BuJnUXVjWfq8UI03
references:
- https://www.secevery.com/toBugInfo?id=1859853039878062082
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8E%A6%E9%97%A8%E5%9B%9B%E4%BF%A1%E9%80%9A%E4%BF%A1%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E5%8E%A6%E9%97%A8%E5%9B%9B%E4%BF%A1%E9%80%9A%E4%BF%A1%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E7%BC%BA%E9%99%B7%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4790.html
---

# 四信视频监控管理系统 /mgrcter/usermgr/user/Login.action 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZL-51DOEMs1FvvMbIcNIaHp7BIMpRDhaqhBi534YZyvK030iJ2oXwaiQsENvxvGH31nJhPNG5D43mOouD8YmMD4aPagoQzS80GYa046EcySFHNaF-U6v8T_2513fjRA-BuJnUXVjWfq8UI03) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：鉴权绕过
- **影响产品**：四信视频监控管理系统
- **收录日期**：2024-11-22
- **PoC 状态**：Not yet public

## 描述

鉴权绕过漏洞是指攻击者通过某些手段绕过系统的正常权限验证机制，获取未授权的访问或执行权限。这种漏洞通常存在于身份验证、授权检查、权限控制等环节的不足或缺陷中，使得未经授权的用户能够访问或操作敏感数据、执行关键操作，甚至获取系统控制权。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1859853039878062082
- https://github.com/adysec/POC/blob/main/wpoc/%E5%8E%A6%E9%97%A8%E5%9B%9B%E4%BF%A1%E9%80%9A%E4%BF%A1%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8/%E5%8E%A6%E9%97%A8%E5%9B%9B%E4%BF%A1%E9%80%9A%E4%BF%A1%E7%A7%91%E6%8A%80%E6%9C%89%E9%99%90%E5%85%AC%E5%8F%B8%E8%A7%86%E9%A2%91%E7%9B%91%E6%8E%A7%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E7%BC%BA%E9%99%B7%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4790.html
