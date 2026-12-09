---
title: 用友 u8cloud refdef 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友U8 Cloud
published: '2024-08-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/LsTIVjltD_Ng3YctqPZJL7rY0CeAVuybQosxDAIoby0MBVoKHBszbOlJ_sTBbi5ifSmVJwzCK_qxIs50_K0_cCt_fSuqaQ
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3371215.html
- https://www.ddpoc.com/DVB-2024-7962.html
- https://ddpoc.com/DVB-2024-8357.html
- https://www.ufida168.com/case_detail/4007.html
---

# 用友 u8cloud refdef 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/LsTIVjltD_Ng3YctqPZJL7rY0CeAVuybQosxDAIoby0MBVoKHBszbOlJ_sTBbi5ifSmVJwzCK_qxIs50_K0_cCt_fSuqaQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友U8 Cloud
- **收录日期**：2024-08-16
- **PoC 状态**：Not yet public

## 描述

U8cloud是用友针对企业级市场推出的云ERP整体解决方案，它全面支持集团管理、异地经营，集采集销多组织业务协同、多工厂制造、人力资源集团管理与服务、客户O2O商业创新。用友U8cloud存在sql注入漏洞，攻击者利用该漏洞获取系统信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/plbplbp/loudong001/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3uapbd.refdef.query%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3371215.html
- https://www.ddpoc.com/DVB-2024-7962.html
- https://ddpoc.com/DVB-2024-8357.html
- https://www.ufida168.com/case_detail/4007.html
