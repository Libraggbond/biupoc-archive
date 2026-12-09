---
title: DataGear 6.1.0存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: ''
published: '2026-10-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JBjRETt1mWHq2NeSL_NisoegiMiBGWyyCO4x4agx35OUTgS-GUaxjyXfVuSD5N3Hx9V2u2P_xvfdvsNut6c
references:
- https://www.ddpoc.com/DVB-2026-11880.html
---

# DataGear 6.1.0存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JBjRETt1mWHq2NeSL_NisoegiMiBGWyyCO4x4agx35OUTgS-GUaxjyXfVuSD5N3Hx9V2u2P_xvfdvsNut6c) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **收录日期**：2026-10-27
- **PoC 状态**：Not yet public

## 描述

DataGear 6.1.0版本中存在SQL注入安全漏洞，该漏洞源于匿名用户标识直接取自客户端Cookie（DG_USER_ID_ANONYMOUS）且未做任何格式校验，并以${}方式拼接进数据权限SQL（commonDataPermissionSqls.xml）。未认证远程攻击者可构造恶意Cookie实现数据权限绕过、越权读取全部业务数据，并可进一步布尔盲注获取系统数据库任意内容（含管理员凭据存储值），结合remember-me静态密钥可离线伪造管理员会话，最终导致未授权管理员接管。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2026-11880.html
