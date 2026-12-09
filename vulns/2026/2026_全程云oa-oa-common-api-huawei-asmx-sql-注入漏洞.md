---
title: 全程云OA /OA/Common/API/Huawei.asmx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 华为
product: 全程云OA
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lYgjnmrO0NLokKoE_0La8wgLj_WjOCQEgQY4nGGJJxL8R7KI8D9wHXbYM4poaigJ_x15v9uODtvACCGHpdWlDBCQAT31-W4YxkYGSWEFpybXtw
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/334/
- https://ddpoc.com/
- https://cn-sec.com/archives/2373418.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
---

# 全程云OA /OA/Common/API/Huawei.asmx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lYgjnmrO0NLokKoE_0La8wgLj_WjOCQEgQY4nGGJJxL8R7KI8D9wHXbYM4poaigJ_x15v9uODtvACCGHpdWlDBCQAT31-W4YxkYGSWEFpybXtw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：全程云OA
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

全程云OA是由全程云软件公司研发的一体化企业办公自动化（OA）管理平台，提供流程审批、文档管理、协同办公、消息通知、人事管理、合同管理等核心功能模块，支持PC端与移动端一体化使用，广泛应用于政府机关、企事业单位等各类组织的日常办公场景。全程云OA /OA/Common/API/Huawei.asmx 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA%E7%B3%BB%E7%BB%9FQCPES.asmx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E5%85%A8%E7%A8%8B%E4%BA%91OA/%E5%85%A8%E7%A8%8B%E4%BA%91OA-svc.asmxSQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.mhtsec.com/334/
- https://ddpoc.com/
- https://cn-sec.com/archives/2373418.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
