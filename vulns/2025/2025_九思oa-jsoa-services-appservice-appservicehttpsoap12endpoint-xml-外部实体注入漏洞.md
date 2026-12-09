---
title: 九思OA /jsoa/services/AppService.AppServiceHttpSoap12Endpoint/ XML 外部实体注入漏洞
cve: ''
severity: 高危
type: XML外部实体注入,HW-2025
vendor: 九思
product: 九思OA
published: '2025-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dUG-rJqhLDeN00BKDD9QCznc8l29m_6krSXqpAEwP9lwiVqcwzlLSlD8mBRQSv98ZnzWOszzfcsYeGKquA1p2yJLDvlbhzbPd1C-SJpyyEfIl7RT13lNyxbUmWERC88BcIehykFuh-gWxYY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/szjr123/JiusiOAExploitTool
- https://www.ddpoc.com/DVB-2024-6705.html
- http://download.csdn.net/blog/column/12769155/141469072
- https://nosec.org/m/share/5891.html
---

# 九思OA /jsoa/services/AppService.AppServiceHttpSoap12Endpoint/ XML 外部实体注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dUG-rJqhLDeN00BKDD9QCznc8l29m_6krSXqpAEwP9lwiVqcwzlLSlD8mBRQSv98ZnzWOszzfcsYeGKquA1p2yJLDvlbhzbPd1C-SJpyyEfIl7RT13lNyxbUmWERC88BcIehykFuh-gWxYY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：XML外部实体注入,HW-2025
- **影响产品**：九思OA
- **收录日期**：2025-07-08
- **PoC 状态**：Not yet public

## 描述

九思OA系统是一款广泛应用于政务、金融等关键业务场景的办公自动化系统。该漏洞存在于九思OA系统的AppService.AppServiceHttpSoap12Endpoint接口中，攻击者可以通过构造恶意的XML数据触发XML外部实体注入（XXE）漏洞，可能导致敏感数据泄露、服务器端请求伪造（SSRF）等安全问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E4%B9%9D%E6%80%9DOA/%E4%B9%9D%E6%80%9DOA%E6%8E%A5%E5%8F%A3WebServiceProxy%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://github.com/szjr123/JiusiOAExploitTool
- https://www.ddpoc.com/DVB-2024-6705.html
- http://download.csdn.net/blog/column/12769155/141469072
- https://nosec.org/m/share/5891.html
