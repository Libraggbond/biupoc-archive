---
title: 大华DSS城市安防监控平台 login_init.action 命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: 大华
product: 大华DSS
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DpVIAr9LEoIaGRhfhPb4yFw4vISP68wbJZlLtVHbVWl-ngylESffrHYIb92QeVOD09sD_APVHL1njG7gk2x9CQSNh2ULkGjMTrJx3JYA_tnUK3djHh-ByNjDuY1dwrr7jg
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0login_init.action%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8Struct2-045%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8706.html
- https://cn-sec.com/archives/2830038.html
- https://stack.chaitin.com/vuldb/detail/91aa3f01-62f7-44c2-b4cf-8fd5ab0f5b78
- https://github.com/zan8in/wy876-POC
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- http://cn-sec.com/archives/tag/dss
---

# 大华DSS城市安防监控平台 login_init.action 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DpVIAr9LEoIaGRhfhPb4yFw4vISP68wbJZlLtVHbVWl-ngylESffrHYIb92QeVOD09sD_APVHL1njG7gk2x9CQSNh2ULkGjMTrJx3JYA_tnUK3djHh-ByNjDuY1dwrr7jg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：大华DSS
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

大华DSS安防监控系统平台采用ApacheStruts2作为网站应用框架。/portal/login_init.action接口存在远程命令执行漏洞，攻击者可以通过在上传文件时修改HTTP请求标头中的ContentType值来触发该漏洞，然后执行该漏洞。系统命令以获取服务器权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E5%A4%A7%E5%8D%8E/%E5%A4%A7%E5%8D%8EDSS%E5%9F%8E%E5%B8%82%E5%AE%89%E9%98%B2%E7%9B%91%E6%8E%A7%E5%B9%B3%E5%8F%B0login_init.action%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8Struct2-045%E5%91%BD%E4%BB%A4%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E.md
- https://ddpoc.com/DVB-2025-8706.html
- https://cn-sec.com/archives/2830038.html
- https://stack.chaitin.com/vuldb/detail/91aa3f01-62f7-44c2-b4cf-8fd5ab0f5b78
- https://github.com/zan8in/wy876-POC
- https://www.gitlink.org.cn/dnrops/2024-HW-PocLib
- http://cn-sec.com/archives/tag/dss
