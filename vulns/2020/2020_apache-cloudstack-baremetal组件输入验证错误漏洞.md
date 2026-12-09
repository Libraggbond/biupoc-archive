---
title: Apache CloudStack baremetal组件输入验证错误漏洞
cve: ''
severity: 严重
type: 其他
vendor: apache
product: Apache CloudStack
published: '2020-05-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Hj16P304gz1Vl-2AAt3UUliJJHA9LK5sm85U1XRTnfAKQp2Kk_rE0BYtbZP3vfo0x7BFg5DVu7qXCPaloLYYFTjUGAUVwQThD3I8zyrlNv-XrT1H
references: []
---

# Apache CloudStack baremetal组件输入验证错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Hj16P304gz1Vl-2AAt3UUliJJHA9LK5sm85U1XRTnfAKQp2Kk_rE0BYtbZP3vfo0x7BFg5DVu7qXCPaloLYYFTjUGAUVwQThD3I8zyrlNv-XrT1H) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：其他
- **影响产品**：Apache CloudStack
- **收录日期**：2020-05-15
- **PoC 状态**：Not yet public

## 描述

Apache CloudStack是美国阿帕奇软件（Apache Software）基金会的一套基础架构即服务（IaaS）云计算平台。该平台主要用于部署和管理大型虚拟机网络。 Apache CloudStack 4.13.1之前版本中的baremetal组件存在输入验证错误漏洞，该漏洞源于程序没有正确验证baremetal虚拟路由中的‘mac’参数。攻击者可利用该漏洞执行任意shell命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
