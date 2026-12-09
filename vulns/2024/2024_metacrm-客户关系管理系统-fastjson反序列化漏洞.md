---
title: MetaCRM 客户关系管理系统 fastjson反序列化漏洞
cve: ''
severity: 严重
type: 反序列化漏洞
vendor: ''
product: MetaCRM
published: '2024-05-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3R_HtF98TR6r16WOCmx6rgGOhIZf_Z_Qu5ZDR5YP9qK0BIP0CBgG5nEyCKqPNXEgPTHDJw0qiDf55VmxVrVYgzNQYpOL-XQjRxgmwcnuSA39kS0M
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BE%8E%E7%89%B9CRM%E7%B3%BB%E7%BB%9F/%E7%BE%8E%E7%89%B9CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3anotherValue%E5%AD%98%E5%9C%A8FastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE.md
- https://vuldb.com/submit/611048
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_566.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Nriver/wy876-POC
- https://github.com/zan8in/wy876-POC
- https://gitee.com/hxyue/POC1
---

# MetaCRM 客户关系管理系统 fastjson反序列化漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3R_HtF98TR6r16WOCmx6rgGOhIZf_Z_Qu5ZDR5YP9qK0BIP0CBgG5nEyCKqPNXEgPTHDJw0qiDf55VmxVrVYgzNQYpOL-XQjRxgmwcnuSA39kS0M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：反序列化漏洞
- **影响产品**：MetaCRM
- **收录日期**：2024-05-30
- **PoC 状态**：Not yet public

## 描述

反序列化漏洞主要发生在应用程序未对用户输入的序列化字符串进行充分检查的情况下，攻击者可以通过构造恶意的序列化数据来进行攻击，从而控制应用程序的行为，执行任意代码，访问或修改敏感数据，甚至可能导致整个系统的控制权被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%BE%8E%E7%89%B9CRM%E7%B3%BB%E7%BB%9F/%E7%BE%8E%E7%89%B9CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3anotherValue%E5%AD%98%E5%9C%A8FastJson%E5%8F%8D%E5%BA%8F%E5%88%97%E5%8C%96RCE.md
- https://vuldb.com/submit/611048
- https://www.hillstonenet.com/subscription-security-services/ips-update-service/2_1_566.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Nriver/wy876-POC
- https://github.com/zan8in/wy876-POC
- https://gitee.com/hxyue/POC1
