---
title: 用友GRP-U8 /ufgovbank XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入
vendor: 用友
product: 用友GRP
published: '2025-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Gc1JeEg68zWdgcJAS51jkPnbbD1OgOj97SZtVuhYzjfJcSxaxwbH6l2XtrvW4KKklT8uw3pL5AJyCurzt_jCF_MCHO-P19JzGtDFvSopvA
references:
- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://cn-sec.com/archives/2548933.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BGRP-U8%E5%AD%98%E5%9C%A8XML%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/yuzly/p/13675224.html
- https://zhuanlan.zhihu.com/p/379317139
- https://stack.chaitin.com/vuldb/detail/a46530aa-9215-4734-862c-9782e26357ae
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-ufgovbank%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4962.html
- https://gitee.com/hxyue/POC1
- https://cn-sec.com/archives/2393045.html
---

# 用友GRP-U8 /ufgovbank XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Gc1JeEg68zWdgcJAS51jkPnbbD1OgOj97SZtVuhYzjfJcSxaxwbH6l2XtrvW4KKklT8uw3pL5AJyCurzt_jCF_MCHO-P19JzGtDFvSopvA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入
- **影响产品**：用友GRP
- **收录日期**：2025-12-12
- **PoC 状态**：Not yet public

## 描述

用友U8 的 /ufgovbank 接口存在 XML 外部实体注入（XXE）漏洞。攻击者可以利用该漏洞读取服务器上的敏感文件或执行其他恶意操作，可能导致敏感信息泄露或系统被进一步利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://cn-sec.com/archives/2548933.html
- https://github.com/0day404/HV-2024-POC/blob/main/%E7%94%A8%E5%8F%8BGRP-U8%E5%AD%98%E5%9C%A8XML%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/yuzly/p/13675224.html
- https://zhuanlan.zhihu.com/p/379317139
- https://stack.chaitin.com/vuldb/detail/a46530aa-9215-4734-862c-9782e26357ae
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BGRP-U8-ufgovbank%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2023-4962.html
- https://gitee.com/hxyue/POC1
- https://cn-sec.com/archives/2393045.html
