---
title: 全程云 /OA/api/2.0/HR/EntryApply/GetEmployeeData SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 全程云
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/k1Y_v45ujW2CrVKVTjuFtrTKYwIkEDGbdC0Ze_AXt83NPhOzMgF0aXq8prVkPefsxzPcYL2vOOhpvHMYvBdJbEnEX3k4pH4TpPx65eFa_ntm7jfereU9sMVrMhkhrXY
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 全程云 /OA/api/2.0/HR/EntryApply/GetEmployeeData SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/k1Y_v45ujW2CrVKVTjuFtrTKYwIkEDGbdC0Ze_AXt83NPhOzMgF0aXq8prVkPefsxzPcYL2vOOhpvHMYvBdJbEnEX3k4pH4TpPx65eFa_ntm7jfereU9sMVrMhkhrXY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：全程云
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

全程云OA是一款由全程云计算有限公司开发的企业办公自动化管理系统，提供人力资源管理、考勤管理、绩效考核、招聘管理、培训管理等核心功能，广泛应用于中大型企业的数字化办公场景。全程云OA的 /OA/api/2.0/HR/EntryApply/GetEmployeeData 接口存在SQL注入漏洞，攻击者可通过type参数构造恶意SQL语句，利用CAST函数进行基于错误的SQL注入，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/hackoadmin/POC2/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
