---
title: 用友NC Cloud /fs/;/console 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: 用友
product: 用友NC Cloud
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/y-QbzGGlsScjuglHitilYrh0DlhA0pFjKaADXmHnS0ZfGuY49hFtSDB09eM69gdmrWW11UL_kJREomW5jyVFZW93_-0_VraTl9s
references:
- https://gobysec.net/updates#Yonyou
---

# 用友NC Cloud /fs/;/console 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/y-QbzGGlsScjuglHitilYrh0DlhA0pFjKaADXmHnS0ZfGuY49hFtSDB09eM69gdmrWW11UL_kJREomW5jyVFZW93_-0_VraTl9s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **影响产品**：用友NC Cloud
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

用友NC-Cloud是用友网络科技公司推出的一款面向中小企业的云服务产品。用友NC-Cloud文件服务器存在root用户绕过，当登入时抓包发现数据包返回的是false，就表明存在漏洞，修改成true放行即可直接登录文件服务器后台。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Yonyou
