---
title: 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/rest/ext/fileServer 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: 天锐绿盾
product: 天锐绿盾审批系统
published: '2026-04-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/A0Fo8iSOM-sMq9RGiHr2-PlljRTTmYnvDL8hSr63_UEJ7Euo4DT5sSXsXmuZ8F_sOW-f3694YHKi-EojamtgOoIqYcr2NKHlXpZYfzYBaCM9lRQkcScAS-XwRXKCAZ1WBXoxn4C4JWlv5JosT9ThmQ
references:
- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://mrxn.net/jswz/trwfe-findFileServerPage-sqli.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.gm7.org/archives/30547
- https://www.gm7.org/archives/33668
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
---

# 天锐绿盾审批系统 /trwfe/login.jsp/.%2e/rest/ext/fileServer 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/A0Fo8iSOM-sMq9RGiHr2-PlljRTTmYnvDL8hSr63_UEJ7Euo4DT5sSXsXmuZ8F_sOW-f3694YHKi-EojamtgOoIqYcr2NKHlXpZYfzYBaCM9lRQkcScAS-XwRXKCAZ1WBXoxn4C4JWlv5JosT9ThmQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：天锐绿盾审批系统
- **收录日期**：2026-04-03
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统的&nbsp;/trwfe/login.jsp/.%2e/rest/ext/fileServer&nbsp;接口存在严重的信息泄露漏洞。攻击者可通过路径遍历方式（/.%2e/）绕过权限验证，未授权访问文件服务器配置信息接口。根据响应内容，该接口直接返回了完整的文件服务器配置详情，包括文件服务器名称、连接用户名、连接密码（经加密处理但算法可逆）、推荐访问地址（IP及端口）、备用地址等信息。其中包含内外网不同访问地址的IP和端口信息，将文件服务器的网络拓扑和认证凭证完全暴露给未授权访问者。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2024-1731013
- https://mrxn.net/jswz/trwfe-findFileServerPage-sqli.html
- https://security.zone.ci/secarticles/wx/486257.html
- https://mrxn.net/jswz/trwfe-data-leak.html
- https://www.gm7.org/archives/30547
- https://www.gm7.org/archives/33668
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-01244
- https://www.this-is-y.top/2025/09/02/%E5%A4%A9%E9%94%90%E7%BB%BF%E7%9B%BE%E5%AE%A1%E6%89%B9%E7%B3%BB%E7%BB%9F/
