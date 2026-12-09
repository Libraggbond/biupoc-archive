---
title: 捷诚管理信息系统 /EnjoyRMIS_WS/WS/POS/cwsoa.asmx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 捷诚管理信息系统
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/laKYz2mlBsbozRbYKQkwQKg9zzUcF0v-eAmY0kmzck2HXQxADFDmcybExAgMDauG6UDS3tkISf9s7f2GqbvRgdsyTV1lQuETCClYVuNQqEIcVrmqSGzNdegStED5ehejIRF-Zw
references:
- https://github.com/adysec/POC/blob/main/wpoc/%E6%8D%B7%E8%AF%9A%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F/%E6%8D%B7%E8%AF%9A%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-10515
- https://github.com/0day404/HV-2024-POC/blob/main/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2228161.html
- https://www.ddpoc.com/DVB-2023-5514.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EnjoyRMIS/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/other/enjoyrmis-sqli.yaml
---

# 捷诚管理信息系统 /EnjoyRMIS_WS/WS/POS/cwsoa.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/laKYz2mlBsbozRbYKQkwQKg9zzUcF0v-eAmY0kmzck2HXQxADFDmcybExAgMDauG6UDS3tkISf9s7f2GqbvRgdsyTV1lQuETCClYVuNQqEIcVrmqSGzNdegStED5ehejIRF-Zw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：捷诚管理信息系统
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

捷诚管理信息系统是一款功能全面，可以支持自营、联营到外柜租赁的管理，其自身带工作流管理工具，能够帮助企业有效的开展内部审批工作。该产品CWSFinanceCommon.asmx、CWSHr.asmx、cwsoa.asmx多处接口存在SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/adysec/POC/blob/main/wpoc/%E6%8D%B7%E8%AF%9A%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9F/%E6%8D%B7%E8%AF%9A%E7%AE%A1%E7%90%86%E4%BF%A1%E6%81%AF%E7%B3%BB%E7%BB%9Fsql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/enjoyrmis-ws-pos-cwsoa-sId-sqli.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-10515
- https://github.com/0day404/HV-2024-POC/blob/main/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2228161.html
- https://www.ddpoc.com/DVB-2023-5514.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/EnjoyRMIS/EnjoyRMIS-GetOAById%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/vulnerabilities/other/enjoyrmis-sqli.yaml
