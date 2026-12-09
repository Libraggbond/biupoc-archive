---
title: OpenTSDB <= 2.4.0 远程代码执行漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: opentsdb
product: OpenTSDB
published: '2020-12-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v7yRR1d54Jmf39dxlWNmjW8iG9qCUpfTz9T1wvf3cFUUW4um3My_9t-RslHGaT-3Nzq9mvEEzhT0TwF32VJTa7u9FXTU
references:
- https://github.com/OpenTSDB/opentsdb/issues/2051
- https://nvd.nist.gov/vuln/detail/CVE-2020-35476
- https://cloud.tencent.com/developer/article/1799695
- https://avd.aliyun.com/detail?id=AVD-2020-35476
- https://www.rapid7.com/db/modules/exploit/linux/http/opentsdb_yrange_cmd_injection/
- https://cn-sec.com/archives/534916.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/111402955
- https://gitee.com/ye_zim4c1/Vulnerability/blob/main/CVE-2020-35476%20OpenTSDB%202.4.0%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://bdziyi.com/6244/
- https://zone.ci/aliyun/ali_nonvd/251711.html
---

# OpenTSDB <= 2.4.0 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v7yRR1d54Jmf39dxlWNmjW8iG9qCUpfTz9T1wvf3cFUUW4um3My_9t-RslHGaT-3Nzq9mvEEzhT0TwF32VJTa7u9FXTU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：OpenTSDB
- **收录日期**：2020-12-16
- **PoC 状态**：Not yet public

## 描述

OpenTSDB是一套开源的、可扩展的分布式时间序列数据库。 OpenTSDB through 2.4.0版本存在命令注入漏洞，该漏洞源于远程代码执行漏洞通过yrange参数中的命令注入，yrange值被写入tmp目录中的gnuplot文件中。然后通过mygnupload .sh shell脚本执行该文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/OpenTSDB/opentsdb/issues/2051
- https://nvd.nist.gov/vuln/detail/CVE-2020-35476
- https://cloud.tencent.com/developer/article/1799695
- https://avd.aliyun.com/detail?id=AVD-2020-35476
- https://www.rapid7.com/db/modules/exploit/linux/http/opentsdb_yrange_cmd_injection/
- https://cn-sec.com/archives/534916.html
- https://blog.csdn.net/xuandao_ahfengren/article/details/111402955
- https://gitee.com/ye_zim4c1/Vulnerability/blob/main/CVE-2020-35476%20OpenTSDB%202.4.0%20%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C.md
- https://bdziyi.com/6244/
- https://zone.ci/aliyun/ali_nonvd/251711.html
