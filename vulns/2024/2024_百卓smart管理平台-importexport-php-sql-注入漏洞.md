---
title: 百卓Smart管理平台 /importexport.php SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 百卓Smart管理平台
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/hT5D_7aS_xN2lseFRmxengfOVq6PU9FFnnPEClf1vLEpkNnYRK-dCQiu0Mm0XZY34XxfIUKoULJikOIMxmmtmaJ8wjwxmEdx2jV_cyomLbrM8BY
references:
- https://gobysec.net/updates#byzoro-Smart
---

# 百卓Smart管理平台 /importexport.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/hT5D_7aS_xN2lseFRmxengfOVq6PU9FFnnPEClf1vLEpkNnYRK-dCQiu0Mm0XZY34XxfIUKoULJikOIMxmmtmaJ8wjwxmEdx2jV_cyomLbrM8BY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：百卓Smart管理平台
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

百卓Smart管理平台是北京百卓网络技术有限公司(以下简称百卓网络)的一款安全网关产品，是一家致力于构建下一代安全互联网的高科技企业。&nbsp;百卓Smart管理平台 /importexport.php 存在SQL注入漏洞，未经身份验证的恶意攻击者可以利用SQL注入漏洞来获取数据库中的信息（如管理员后端密码、网站用户个人信息），甚至以高权限向服务器写入命令，进一步获得服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#byzoro-Smart
