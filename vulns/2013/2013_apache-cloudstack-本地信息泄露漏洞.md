---
title: Apache CloudStack 本地信息泄露漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: apache
product: Apache CloudStack
published: '2013-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v96PL62BbPCxT9fnX70TAHwEKFOji9DvYyNpup8gw_3nhsquRB1YC7wMcoL8oFnC_bik2XA6Q4g7RTkwP5AKXP6h2xEb
references: []
---

# Apache CloudStack 本地信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v96PL62BbPCxT9fnX70TAHwEKFOji9DvYyNpup8gw_3nhsquRB1YC7wMcoL8oFnC_bik2XA6Q4g7RTkwP5AKXP6h2xEb) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Apache CloudStack
- **收录日期**：2013-01-23
- **PoC 状态**：Not yet public

## 描述

CloudStack是美国阿帕奇（Apache）软件基金会的一套开源的云计算软件。该软件可用于部署、管理、配置公共和私有云（IaaS）。 Apache CloudStack 4.0.0-incubating和Citrix CloudPlatform (formerly Citrix CloudStack) 3.0.6之前版本中存在漏洞，该漏洞源于log4j.conf日志文件中存储敏感信息。本地攻击者利用该漏洞获得(1)被createSSHKeyPair API记录的SSH私钥，(2)被AddHost API记录的已添加的主机密码，或被(3)DeployVM或(4)ResetPasswordForVM API所记录的已添加的VM密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
