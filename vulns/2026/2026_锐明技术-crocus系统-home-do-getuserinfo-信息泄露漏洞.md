---
title: 锐明技术 Crocus系统 /Home.do GetUserInfo 信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄露
vendor: ''
product: 锐明技术Crocus系统
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xQBXhn8ySEP8_vHErr_F27YGMYjIs5Zbs0TlI-DLGo3V5T3Q9q4OJyegxkm52krLmeGriNaJZGbwH25BCWHRjxNSSzyI7tfp4_8_Y7XauS8o5RZ5cIzoeQnxZ_I
references:
- https://ddpoc.com/DVB-2024-8182.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9FService.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2937741.html
- https://blog.csdn.net/qq_48368964/article/details/141138692
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://starmap.dbappsecurity.com.cn/info/7222
---

# 锐明技术 Crocus系统 /Home.do GetUserInfo 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xQBXhn8ySEP8_vHErr_F27YGMYjIs5Zbs0TlI-DLGo3V5T3Q9q4OJyegxkm52krLmeGriNaJZGbwH25BCWHRjxNSSzyI7tfp4_8_Y7XauS8o5RZ5cIzoeQnxZ_I) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：锐明技术Crocus系统
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

锐明技术 Crocus系统是深圳市锐明技术股份有限公司推出的一款智能交通综合管理平台。该系统集视频监控、GPS定位、驾驶员行为分析、油耗管理等多种功能于一体，广泛应用于公交、客运、货运、出租车等交通运输行业，帮助企业实现车辆运营数字化管理。Crocus系统 /Home.do 接口存在信息泄露漏洞，未授权攻击者可通过构造特定请求获取系统用户账号密码等敏感信息，造成严重的数据泄露风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://ddpoc.com/DVB-2024-8182.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9F/%E9%94%90%E6%98%8E%E6%8A%80%E6%9C%AFCrocus%E7%B3%BB%E7%BB%9FService.do%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/2937741.html
- https://blog.csdn.net/qq_48368964/article/details/141138692
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://starmap.dbappsecurity.com.cn/info/7222
