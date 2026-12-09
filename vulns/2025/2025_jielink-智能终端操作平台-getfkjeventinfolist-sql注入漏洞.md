---
title: JieLink+智能终端操作平台 GetFkjEventInfoList SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: JieLink+智能终端操作平台
published: '2025-04-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kCqqXuYP-fTVhcElMcif_UltTrEo56OfoMzwWMMyXG2tM7wq1uSMAJpuXuz5QfPbs1POOuwlA0HK7i-0revQg7yPm_6KFz9BGVdzSnXXVjfU_2H-w2vfQuN2xjTi788
references:
- https://www.ddpoc.com/DVB-2025-9067.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/6410
- https://avd.aliyun.com/detail?id=AVD-2021-895916
- https://cn.t00ls.com/articles-73474.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/tag/jielink
- https://www.ddpoc.com/DVB-2022-3571.html
- https://ask.csdn.net/questions/8396553
- https://www.gm7.org/archives/32778
---

# JieLink+智能终端操作平台 GetFkjEventInfoList SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kCqqXuYP-fTVhcElMcif_UltTrEo56OfoMzwWMMyXG2tM7wq1uSMAJpuXuz5QfPbs1POOuwlA0HK7i-0revQg7yPm_6KFz9BGVdzSnXXVjfU_2H-w2vfQuN2xjTi788) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：JieLink+智能终端操作平台
- **收录日期**：2025-04-11
- **PoC 状态**：Not yet public

## 描述

JieLink+智能终端操作平台 是由 深圳市捷顺科技实业股份有限公司（Jieshun） 开发的一款面向物联网（IoT）和智能终端管理的软件平台。其中GetFkjEventInfoList接口存在SQL注入漏洞，攻击者可通过构造恶意请求参数注入非法SQL指令，从而绕过认证获取数据库敏感信息或执行未授权操作。该漏洞源于未对用户输入的参数进行充分的过滤和预编译处理，建议采取修复措施包括：严格校验输入参数、使用参数化查询或ORM框架、升级至官方最新安全版本，并部署WAF等防护措施进行应急防护。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2025-9067.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JieLink/JieLink+%E6%99%BA%E8%83%BD%E7%BB%88%E7%AB%AF%E6%93%8D%E4%BD%9C%E5%B9%B3%E5%8F%B0%E5%AD%98%E5%9C%A8sql%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://starmap.dbappsecurity.com.cn/info/6410
- https://avd.aliyun.com/detail?id=AVD-2021-895916
- https://cn.t00ls.com/articles-73474.html
- https://zhuanlan.zhihu.com/p/1932214870562047555
- https://www.secevery.com/toBugInfo?id=1913125198498676738
- https://cn-sec.com/archives/tag/jielink
- https://www.ddpoc.com/DVB-2022-3571.html
- https://ask.csdn.net/questions/8396553
- https://www.gm7.org/archives/32778
