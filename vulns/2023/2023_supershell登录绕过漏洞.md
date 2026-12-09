---
title: Supershell登录绕过漏洞
cve: ''
severity: 严重
type: 不安全的配置
vendor: ''
product: Supershell
published: '2023-09-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vm4PYTI8JDwIOKY0lYq2JYpgtSm5i9DqZo1fdXW8YMI8mJUJLce_NDN96JLk4N87s9PMkt4QDQ
references:
- https://www.0xby.com/4552.html
- https://www.0xby.com/4535.html
- https://x.threatbook.com/v5/article?threatInfoID=110693
- https://www.cnblogs.com/CVE-Lemon/p/17949437
- https://github.com/tdragon6/Supershell/blob/main/README_EN.md
- https://github.com/tdragon6/Supershell/wiki/%E5%BF%AB%E9%80%9F%E4%BD%BF%E7%94%A8
---

# Supershell登录绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vm4PYTI8JDwIOKY0lYq2JYpgtSm5i9DqZo1fdXW8YMI8mJUJLce_NDN96JLk4N87s9PMkt4QDQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：不安全的配置
- **影响产品**：Supershell
- **收录日期**：2023-09-11
- **PoC 状态**：Not yet public

## 描述

1. Supershell如果使用了配置文件中默认的salt值，则可以伪造jwt进行登录绕过2. Supershell中内置了share_password变量，默认值为tragon6的md5值，鉴权接口发现 share_password 有效后会使用相同salt生成JWT令牌存储在share_token中，用户名 为anonymous，又因为用户名不影响管理员鉴权，故可使用默认的share_password登录，直接从响应Set-cookie中的 share_token替换到cookie中的token，即可绕过登录

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.0xby.com/4552.html
- https://www.0xby.com/4535.html
- https://x.threatbook.com/v5/article?threatInfoID=110693
- https://www.cnblogs.com/CVE-Lemon/p/17949437
- https://github.com/tdragon6/Supershell/blob/main/README_EN.md
- https://github.com/tdragon6/Supershell/wiki/%E5%BF%AB%E9%80%9F%E4%BD%BF%E7%94%A8
