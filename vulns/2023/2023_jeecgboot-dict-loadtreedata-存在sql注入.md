---
title: JeecgBoot /dict/loadTreeData 存在SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: jeecg
product: Jeecg
published: '2023-07-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pu0Rohst2J2-j1jim7vcUZC-IyqESkINz9jKbxhesbY3MiJsGZ_w7aTCOHj_JxQZFu0aO6AV8UV2V5OWwObcwZ43fUU4
references:
- https://github.com/jeecgboot/JeecgBoot/issues/5173
- https://avd.aliyun.com/detail?id=AVD-2023-38992
- https://zhi.oscs1024.com/4534.html
- https://www.venustech.com.cn/new_type/aqtg/20230731/25997.html
- https://www.cnvd.org.cn/patchInfo/show/327431
- https://vulners.com/cve/CVE-2023-38992
---

# JeecgBoot /dict/loadTreeData 存在SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pu0Rohst2J2-j1jim7vcUZC-IyqESkINz9jKbxhesbY3MiJsGZ_w7aTCOHj_JxQZFu0aO6AV8UV2V5OWwObcwZ43fUU4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：Jeecg
- **收录日期**：2023-07-29
- **PoC 状态**：Not yet public

## 描述

JeecgBoot 是JeecgBoot社区的一款基于代码生成器的低代码平台。JeecgBoot版本<3.5.3中，由于org.jeecg.modules.system.controller.SysDictController中的loadTreeData方法未对用户传入的SQL字符进行过滤，经过身份验证的威胁者可通过向/sys/dict/loadTreeData发送恶意请求导致SQL注入。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/jeecgboot/JeecgBoot/issues/5173
- https://avd.aliyun.com/detail?id=AVD-2023-38992
- https://zhi.oscs1024.com/4534.html
- https://www.venustech.com.cn/new_type/aqtg/20230731/25997.html
- https://www.cnvd.org.cn/patchInfo/show/327431
- https://vulners.com/cve/CVE-2023-38992
