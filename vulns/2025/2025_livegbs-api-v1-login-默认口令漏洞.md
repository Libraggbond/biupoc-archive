---
title: LiveGBS /api/v1/login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: ''
product: LiveGBS
published: '2025-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/lwfc9WsaIV1bGBUymqXVVZ2qo7kih0m_n--ZD1KQodrgUJBokMH_hfceqgsnh4smcZTao8GjRKcnidQXV4ES8GT34g
references:
- https://cn-sec.com/archives/3094016.html
- https://cn-sec.com/archives/2714974.html
- https://www.cnblogs.com/Domren/articles/19068604
- https://github.com/admin772/POC/blob/main/LiveGBS/LiveGBS%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC/blob/main/LiveGBS/LiveGBS%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E7%BC%BA%E9%99%B7%E6%BC%8F%E6%B4%9E(CNVD-2023-72138).md
- https://www.liveqing.com/docs/download/LiveGBS.html
---

# LiveGBS /api/v1/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/lwfc9WsaIV1bGBUymqXVVZ2qo7kih0m_n--ZD1KQodrgUJBokMH_hfceqgsnh4smcZTao8GjRKcnidQXV4ES8GT34g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：LiveGBS
- **收录日期**：2025-04-30
- **PoC 状态**：Not yet public

## 描述

LiveGBS是一款国标(GB28181)流媒体服务软件，可提供提供用户管理及Web可视化页面管理，开源的前端页面源码；提供设备状态管理，可实时查看设备是否掉线等信息等。安徽青柿信息科技有限公司LiveGBS存在弱口令漏洞，admin/admin。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3094016.html
- https://cn-sec.com/archives/2714974.html
- https://www.cnblogs.com/Domren/articles/19068604
- https://github.com/admin772/POC/blob/main/LiveGBS/LiveGBS%E4%BB%BB%E6%84%8F%E7%94%A8%E6%88%B7%E5%AF%86%E7%A0%81%E9%87%8D%E7%BD%AE%E6%BC%8F%E6%B4%9E.md
- https://github.com/Nriver/wy876-POC/blob/main/LiveGBS/LiveGBS%E5%AD%98%E5%9C%A8%E9%80%BB%E8%BE%91%E7%BC%BA%E9%99%B7%E6%BC%8F%E6%B4%9E(CNVD-2023-72138).md
- https://www.liveqing.com/docs/download/LiveGBS.html
