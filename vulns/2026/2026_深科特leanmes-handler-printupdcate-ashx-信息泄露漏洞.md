---
title: 深科特LEANMES /Handler/PrintUpdcate.ashx 信息泄露漏洞
cve: ''
severity: ''
type: 信息泄露
vendor: 深科特
product: 深科特LEANMES
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/a-3OmJo8Hcp6phoploA_pcHjldIFtrn6IGLAYBR0BX0DVbW_MjofeiBLrzYwbTIuwm9KDbVcjVMIOch8HMKVtIAwWDXVUrkGeH-ncNSmTXmiT72UV98PdxU
references:
- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3603427.html
- https://www.sz-skt.com/
---

# 深科特LEANMES /Handler/PrintUpdcate.ashx 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/a-3OmJo8Hcp6phoploA_pcHjldIFtrn6IGLAYBR0BX0DVbW_MjofeiBLrzYwbTIuwm9KDbVcjVMIOch8HMKVtIAwWDXVUrkGeH-ncNSmTXmiT72UV98PdxU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **漏洞类型**：信息泄露
- **影响产品**：深科特LEANMES
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

深科特LEANMES是一款专业的制造执行系统(MES)，面向离散制造业，由深圳市深科特自动化有限公司开发。该系统广泛应用于电子、汽车、机械等制造行业，用于生产计划、物料管理、质量控制、设备管理等核心业务模块。系统采用B/S架构，基于.NET Framework技术栈实现。漏洞详情：深科特LEANMES系统的Handler/PrintUpdate.ashx接口存在严重的信息泄露漏洞。攻击者无需任何身份验证，仅需向该接口发送包含action=GetDownLoadFile和version=1参数的POST请求，即可直接获取系统内所有上传文件的完整列表。这些泄露的文件信息包括版本配置文件、系统字体资源、生产数据标签等敏感信息，完整暴露了系统的文件结构、客户订单信息和生产工艺数据。攻击者可以通过分析这些文件名称推断出客户关系、产品型号、生产周期等商业机密信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3603427.html
- https://www.sz-skt.com/
