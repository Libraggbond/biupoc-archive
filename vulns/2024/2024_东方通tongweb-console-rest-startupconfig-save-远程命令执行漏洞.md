---
title: 东方通TongWeb console/rest/startupconfig/save 远程命令执行漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 东方通
product: 东方通TongWeb
published: '2024-07-11 18:04:49'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5fgQo-ZF81P33PyShR2WtdzAGDafwEmh_9hzwIrjfPKCCF8DHuwwTHyD8wVODvGGq1_c85d3b3d1Q5SSWL8ugx2M7azFJ5peIr4Uz-zRUT-45sPXiY--WJm90Y33brz54l_UNA
references:
- https://github.com/ax1sX/SecurityList/blob/main/Server/TongWeb.md
- https://buaq.net/go-174522.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700226
- https://zone.ci/aliyun/ali_nonvd/244670.html
- https://www.tongtech.com/download.html
- https://www.lsgx.com.cn/info/tzgg_info/8889.html
- https://www.sxxdckj.com/cms/a/TongWeb-guan-li-kong-zhi-tai-cun-zai-ming-ling-zhi-xing-lou-dong-CNVD-2022-16268.html
---

# 东方通TongWeb console/rest/startupconfig/save 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5fgQo-ZF81P33PyShR2WtdzAGDafwEmh_9hzwIrjfPKCCF8DHuwwTHyD8wVODvGGq1_c85d3b3d1Q5SSWL8ugx2M7azFJ5peIr4Uz-zRUT-45sPXiY--WJm90Y33brz54l_UNA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：东方通TongWeb
- **收录日期**：2024-07-11 18:04:49
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/ax1sX/SecurityList/blob/main/Server/TongWeb.md
- https://buaq.net/go-174522.html
- https://avd.aliyun.com/detail?id=AVD-2023-1700226
- https://zone.ci/aliyun/ali_nonvd/244670.html
- https://www.tongtech.com/download.html
- https://www.lsgx.com.cn/info/tzgg_info/8889.html
- https://www.sxxdckj.com/cms/a/TongWeb-guan-li-kong-zhi-tai-cun-zai-ming-ling-zhi-xing-lou-dong-CNVD-2022-16268.html
