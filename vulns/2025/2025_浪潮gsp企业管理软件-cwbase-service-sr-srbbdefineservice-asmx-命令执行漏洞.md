---
title: 浪潮GSP企业管理软件 /cwbase/service/sr/srbbdefineservice.asmx 命令执行漏洞
cve: ''
severity: 高危
type: 命令执行,HW-2025
vendor: 浪潮
product: 浪潮GSP
published: '2025-11-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1P_OeuXtBqOKnf1zJhmhUmEC7P-QH9NQq3wW-zYq2bP9AQ6k3MRx7mpvJsv6nAoxDmoy3m1FIKpWWaDXj9ZCFGyUYidLjAGw2wZb5lFiTV7ZJkyvuNbaaadPHguOgsEi22gM_HpBCWBRf_9b
references:
- https://rivers.chaitin.cn/vuldb/bda9a070-6d23-45df-a63c-3c1b4982808d
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://cn-sec.com/archives/3011481.html
- https://blog.csdn.net/user_hs/article/details/145191828
- https://blog.csdn.net/wuwenshequ/article/details/141646367
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%AA%E6%BD%AE%E4%BA%91/%E6%B5%AA%E6%BD%AE%E4%BA%91%E8%B4%A2%E5%8A%A1%E7%B3%BB%E7%BB%9Fbizintegrationwebservice.asmx%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
---

# 浪潮GSP企业管理软件 /cwbase/service/sr/srbbdefineservice.asmx 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1P_OeuXtBqOKnf1zJhmhUmEC7P-QH9NQq3wW-zYq2bP9AQ6k3MRx7mpvJsv6nAoxDmoy3m1FIKpWWaDXj9ZCFGyUYidLjAGw2wZb5lFiTV7ZJkyvuNbaaadPHguOgsEi22gM_HpBCWBRf_9b) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：命令执行,HW-2025
- **影响产品**：浪潮GSP
- **收录日期**：2025-11-28
- **PoC 状态**：Not yet public

## 描述

浪潮GSP企业管理软件是一款企业管理系统，广泛应用于企业的财务、供应链和人力资源管理中。该漏洞存在于/cwbase/service/sr/srbbdefineservice.asmx接口中，攻击者可以通过发送特制的SOAP请求，利用漏洞执行任意代码，可能导致服务器被完全控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://rivers.chaitin.cn/vuldb/bda9a070-6d23-45df-a63c-3c1b4982808d
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.10
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://cn-sec.com/archives/3011481.html
- https://blog.csdn.net/user_hs/article/details/145191828
- https://blog.csdn.net/wuwenshequ/article/details/141646367
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E6%B5%AA%E6%BD%AE%E4%BA%91/%E6%B5%AA%E6%BD%AE%E4%BA%91%E8%B4%A2%E5%8A%A1%E7%B3%BB%E7%BB%9Fbizintegrationwebservice.asmx%E5%AD%98%E5%9C%A8%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
