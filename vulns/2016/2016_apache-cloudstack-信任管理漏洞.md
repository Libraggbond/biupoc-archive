---
title: Apache CloudStack 信任管理漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: apache
product: Apache CloudStack
published: '2016-02-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KGuNXWFt6U3hhMt-yY5HdliglqerFSavcnjVFwxlxdAIaQbs4-jjwW3u2K8lOva65INKr_lC4Q6GO6aFyUyd
references: []
---

# Apache CloudStack 信任管理漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KGuNXWFt6U3hhMt-yY5HdliglqerFSavcnjVFwxlxdAIaQbs4-jjwW3u2K8lOva65INKr_lC4Q6GO6aFyUyd) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：Apache CloudStack
- **收录日期**：2016-02-09
- **PoC 状态**：Not yet public

## 描述

Apache CloudStack是美国阿帕奇（Apache）软件基金会的一套开源的云计算软件。该软件可用于部署、管理、配置公共和私有云（IaaS）。 Apache CloudStack 4.5.1及之前版本中存在安全漏洞，该漏洞源于程序转移KVM虚拟机时没有正确保存VNC密码。远程攻击者可通过连接VNC服务器利用该漏洞获取访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
