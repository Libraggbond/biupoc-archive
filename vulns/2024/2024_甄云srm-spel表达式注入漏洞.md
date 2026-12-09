---
title: 甄云SRM SpEL表达式注入漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: 甄云SRM
published: '2024-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MPSc_ut2c5h-jrAe3F5Kk9BSUqpVkC2WLjLo9mof2rGOjwQ9c5eVw7VrXXD0OtZ60MSEbWla8NCSbOBtKw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%8A%E6%B5%B7%E7%94%84%E4%BA%91/%E7%94%84%E4%BA%91SRM%E4%BA%91%E5%B9%B3%E5%8F%B0SpEL%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18301).md
- https://www.secevery.com/toBugInfo?id=1816739696349454337
- https://blog.csdn.net/qq_41904294/article/month/2024/08/02
- https://ddpoc.com/DVB-2024-7902.html
- https://wiki.shikangsi.com/profile/1352/?page=2
- https://github.com/hackoadmin/POC2
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%8A%E6%B5%B7%E7%94%84%E4%BA%91/%E7%94%84%E4%BA%91SRM%E4%BA%91%E5%B9%B3%E5%8F%B0SpEL%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18301).md
---

# 甄云SRM SpEL表达式注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MPSc_ut2c5h-jrAe3F5Kk9BSUqpVkC2WLjLo9mof2rGOjwQ9c5eVw7VrXXD0OtZ60MSEbWla8NCSbOBtKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：甄云SRM
- **收录日期**：2024-08-13
- **PoC 状态**：Not yet public

## 描述

甄云SRM系统中的SpEL表达式注入漏洞允许攻击者通过构造特定的请求，利用SpEL表达式在服务器上执行任意代码。由于系统未对传入的表达式进行充分验证，攻击者可以远程执行恶意代码，从而控制服务器或获取敏感信息，给系统安全带来严重威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E4%B8%8A%E6%B5%B7%E7%94%84%E4%BA%91/%E7%94%84%E4%BA%91SRM%E4%BA%91%E5%B9%B3%E5%8F%B0SpEL%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18301).md
- https://www.secevery.com/toBugInfo?id=1816739696349454337
- https://blog.csdn.net/qq_41904294/article/month/2024/08/02
- https://ddpoc.com/DVB-2024-7902.html
- https://wiki.shikangsi.com/profile/1352/?page=2
- https://github.com/hackoadmin/POC2
- https://k0u1g.cn/VulnLib/%E6%BC%8F%E6%B4%9E%E5%BA%932024.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B8%8A%E6%B5%B7%E7%94%84%E4%BA%91/%E7%94%84%E4%BA%91SRM%E4%BA%91%E5%B9%B3%E5%8F%B0SpEL%E8%A1%A8%E8%BE%BE%E5%BC%8F%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E(XVE-2024-18301).md
