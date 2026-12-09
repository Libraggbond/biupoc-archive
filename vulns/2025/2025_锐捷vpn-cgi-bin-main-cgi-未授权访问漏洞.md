---
title: 锐捷vpn /cgi-bin/main.cgi 未授权访问漏洞
cve: ''
severity: 中危
type: 未授权访问,两高一弱2025
vendor: 锐捷
product: 锐捷vpn
published: '2025-09-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nsVKSap4G-4L6uxeZQGspExP5LmoeGajKv_kZs6KtByzndmu1HkWktNR_sO3Gk4VjBbkX0dSSumnDDCBNww1wt3tD2vTBRrPkdE
references:
- https://github.com/tzwlhack/Vulnerability/blob/main/%E9%94%90%E6%8D%B7SSL%20VPN%20%E8%B6%8A%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-SSL-VPN-%E8%B6%8A%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43526443/article/details/114284015
- https://cn-sec.com/archives/3648504.html
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/%E5%AE%89%E9%98%B2%E8%AE%BE%E5%A4%87/SecDevice-Exploits.md
- https://mp.weixin.qq.com/s/acU0CNhyNkKl99o1Iv3N-w
---

# 锐捷vpn /cgi-bin/main.cgi 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nsVKSap4G-4L6uxeZQGspExP5LmoeGajKv_kZs6KtByzndmu1HkWktNR_sO3Gk4VjBbkX0dSSumnDDCBNww1wt3tD2vTBRrPkdE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问,两高一弱2025
- **影响产品**：锐捷vpn
- **收录日期**：2025-09-05
- **PoC 状态**：Not yet public

## 描述

Ruijie SSL VPN 存在安全漏洞，其中未授权访问漏洞主要源于系统对某些特定URL或API接口的访问控制不当。攻击者在无需提供有效用户名和密码的情况下，通过直接访问这些存在缺陷的接口，可以绕过正常的身份验证机制。具体表现为，系统某个或多个功能页面（例如，用于显示在线用户、读取系统日志、获取配置信息或执行某些管理操作的页面）未能对访问者的会话状态或权限级别进行严格校验。远程攻击者只需构造特定的HTTP请求，即可直接访问这些受保护的页面，从而获取敏感信息或执行未授权操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/tzwlhack/Vulnerability/blob/main/%E9%94%90%E6%8D%B7SSL%20VPN%20%E8%B6%8A%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/iot/%E9%94%90%E6%8D%B7-SSL-VPN-%E8%B6%8A%E6%9D%83%E8%AE%BF%E9%97%AE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/weixin_43526443/article/details/114284015
- https://cn-sec.com/archives/3648504.html
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/%E5%AE%89%E9%98%B2%E8%AE%BE%E5%A4%87/SecDevice-Exploits.md
- https://mp.weixin.qq.com/s/acU0CNhyNkKl99o1Iv3N-w
