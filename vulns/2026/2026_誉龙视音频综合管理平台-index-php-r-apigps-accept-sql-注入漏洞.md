---
title: 誉龙视音频综合管理平台 /index.php?r=apiGps/accept SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ''
published: '2026-11-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/FbXPZON_nQU4fBtTISB-3h22zWoViU9_l79bKYLH7eL35VAFPC8oKq-1Lru5XXMhXYqeJgqMwkpX4TaZ6y1L2SMqVutZp1B29XLMyBG7Jey5bEH6jPkN9xlcxS615LMPRp9Or3eV6Co
references:
- https://gobysec.net/updates#
---

# 誉龙视音频综合管理平台 /index.php?r=apiGps/accept SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/FbXPZON_nQU4fBtTISB-3h22zWoViU9_l79bKYLH7eL35VAFPC8oKq-1Lru5XXMhXYqeJgqMwkpX4TaZ6y1L2SMqVutZp1B29XLMyBG7Jey5bEH6jPkN9xlcxS615LMPRp9Or3eV6Co) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-11-12
- **PoC 状态**：Not yet public

## 描述

誉龙视音频综合管理平台是深圳誉龙数字技术有限公司推出的视音频记录、传输与管理平台，采用 PHP 架构通过 index.php 路由参数分发请求，广泛用于执法记录仪与视音频业务的定位、回传与管理场景。其 GPS 定位上报接口 /index.php?r=apiGps/accept 存在 SQL 注入漏洞，未认证攻击者可构造注入报文获取数据库敏感信息（如管理员口令、用户资料），高危权限下甚至可向服务器写入后门进一步控制系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
