---
title: 大华ICC智能物联管理平台 /evo-apigw/evo-cascade/mas/upper-domains 信息泄露漏洞（CNVD-2022-85067）
cve: ''
severity: 高危
type: 信息泄露
vendor: 大华
product: 大华ICC智能物联管理平台
published: '2026-06-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SfJ6zodmR-OZJ-_LTWUU8ctEE9MDKbVbK2u8nn7mWHbiYmQgMxULUFmJrahx7jBC-2i2MNxhlqKxY3h_rlDjp3NqAumZCXmjJrssITZrAswLdIq34ScXAq02TnvmBQd2Pja1FrAEbLqLLhlQ-OPwb1WipvDFeUbJ6oFJnciiYdNCmBJBTMWvnnwXV395
references:
- https://avd.aliyun.com/detail?id=AVD-2023-1700257
- https://zone.ci/aliyun/ali_nonvd/243132.html
- http://www.pdr.cn/archives/76805.html
- https://avd.aliyun.com/search?q=cnvd&page=35
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/dahua/dahua-icc-backdoor-user.yaml
- https://s4e.io/tools/dahua-intelligent-iot-information-disclosure-vulnerability-detection-scanner
---

# 大华ICC智能物联管理平台 /evo-apigw/evo-cascade/mas/upper-domains 信息泄露漏洞（CNVD-2022-85067）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SfJ6zodmR-OZJ-_LTWUU8ctEE9MDKbVbK2u8nn7mWHbiYmQgMxULUFmJrahx7jBC-2i2MNxhlqKxY3h_rlDjp3NqAumZCXmjJrssITZrAswLdIq34ScXAq02TnvmBQd2Pja1FrAEbLqLLhlQ-OPwb1WipvDFeUbJ6oFJnciiYdNCmBJBTMWvnnwXV395) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄露
- **影响产品**：大华ICC智能物联管理平台
- **收录日期**：2026-06-05
- **PoC 状态**：Not yet public

## 描述

大华ICC智能物联管理平台是浙江大华技术股份有限公司推出的企业级视频监控综合管理平台，广泛应用于安防监控、智慧城市、交通管理、楼宇管理等场景。该产品提供视频设备管理、存储管理、解码显示、智能分析等核心功能，支持多级联网和跨区域管理。大华ICC智能物联管理平台 /evo-apigw/evo-cascade/mas/upper-domains 接口存在信息泄露漏洞，攻击者可获取系统的 access_token、refresh_token、masIp、masPort 等敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://avd.aliyun.com/detail?id=AVD-2023-1700257
- https://zone.ci/aliyun/ali_nonvd/243132.html
- http://www.pdr.cn/archives/76805.html
- https://avd.aliyun.com/search?q=cnvd&page=35
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/vulnerabilities/dahua/dahua-icc-backdoor-user.yaml
- https://s4e.io/tools/dahua-intelligent-iot-information-disclosure-vulnerability-detection-scanner
