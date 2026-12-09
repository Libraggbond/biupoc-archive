---
title: 百卓Smart管理平台 /sysmanage/licence.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,AI
vendor: ''
product: 百卓Smart管理平台
published: '2025-06-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dWmcoxk5oPm8MHfQoofaJSjL9FxX-sdRV_lsYbWkBjNpxoa6Ez8BHMmjnk3vPfeEik5_9p0iKpt6fx78kTddcDmzCaPoIZVknPWR-SQ3KlaMz30VpfVfGeu0PMg
references:
- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://blog.csdn.net/qq_60614981/article/details/133861337
- https://cn-sec.com/archives/2854887.html
- https://avd.aliyun.com/detail?id=AVD-2023-5492
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E4%B8%8D%E5%A4%9F%E5%AE%89%E5%85%A8%5D-2023-8-4-Smart%20S85F%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%9C%80%E6%96%B0%E6%BC%8F%E6%B4%9E%E4%B8%A4%E6%9E%9A%20CVE-2023-4120%E5%92%8CCVE-2023-4121.md
- https://stack.chaitin.com/poc/detail/3521
- https://www.ddpoc.com/DVB-2023-5071.html
---

# 百卓Smart管理平台 /sysmanage/licence.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dWmcoxk5oPm8MHfQoofaJSjL9FxX-sdRV_lsYbWkBjNpxoa6Ez8BHMmjnk3vPfeEik5_9p0iKpt6fx78kTddcDmzCaPoIZVknPWR-SQ3KlaMz30VpfVfGeu0PMg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,AI
- **影响产品**：百卓Smart管理平台
- **收录日期**：2025-06-20
- **PoC 状态**：Not yet public

## 描述

百卓Smart管理平台是北京百卓网络技术有限公司开发的一款安全网关产品。该漏洞存在于licence.php接口中，未经身份验证的攻击者可以通过上传恶意后门文件，执行任意指令，从而获得服务器权限并操纵服务器文件。此漏洞可能导致敏感数据泄露、服务器被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/baizhuosmart-licence-rce.html
- https://blog.csdn.net/qq_60614981/article/details/133861337
- https://cn-sec.com/archives/2854887.html
- https://avd.aliyun.com/detail?id=AVD-2023-5492
- https://mrxn.net/jswz/baizhuosmart-uploadfile-rce.html
- https://github.com/izj007/wechat/blob/main/articles/%5B%E4%B8%8D%E5%A4%9F%E5%AE%89%E5%85%A8%5D-2023-8-4-Smart%20S85F%E7%AE%A1%E7%90%86%E7%B3%BB%E7%BB%9F%20%E6%9C%80%E6%96%B0%E6%BC%8F%E6%B4%9E%E4%B8%A4%E6%9E%9A%20CVE-2023-4120%E5%92%8CCVE-2023-4121.md
- https://stack.chaitin.com/poc/detail/3521
- https://www.ddpoc.com/DVB-2023-5071.html
