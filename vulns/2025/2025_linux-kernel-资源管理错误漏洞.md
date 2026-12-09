---
title: Linux kernel 资源管理错误漏洞
cve: ''
severity: 高危
type: 其他
vendor: ''
product: Linux kernel
published: '2025-02-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/gpgq41iC0dDwc1NOE8CZzOTF0E_X20NvzXEvXTRp7li3xlHK2s2vWB77TOF_YlpSDJCPUNkbRgH4WTsy6s6-EA
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05375
- https://xxh.nyist.edu.cn/info/1024/2042.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1652
- https://security.bnu.edu.cn/ldgg/130482.html
- https://www.sxxdckj.com/cms/a/Linux-kernel-zi-yuan-guan-li-cuo-wu-lou-dong-CNVD-2024-39361.html
- https://vulners.com/cnnvd/CNNVD-202408-2503
- https://cve.imfht.com/detail/CVE-2023-4622
- https://www.h3c.com/cn/d_201905/1178856_30003_0.htm
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3762
- https://www.knowsafe.com/ti/info/0/993331
- https://avd.aliyun.com/detail?id=AVD-2021-4028
- https://www.cnvd.org.cn/patchInfo/show/234262
---

# Linux kernel 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/gpgq41iC0dDwc1NOE8CZzOTF0E_X20NvzXEvXTRp7li3xlHK2s2vWB77TOF_YlpSDJCPUNkbRgH4WTsy6s6-EA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：其他
- **影响产品**：Linux kernel
- **收录日期**：2025-02-12
- **PoC 状态**：Not yet public

## 描述

Linux kernel是美国Linux基金会的开源操作系统Linux所使用的内核。 Linux kernel存在资源管理错误漏洞，该漏洞源于在 CPU 热拔插期间未正确同步释放资源。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2025-05375
- https://xxh.nyist.edu.cn/info/1024/2042.htm
- https://avd.aliyun.com/detail?id=AVD-2023-1652
- https://security.bnu.edu.cn/ldgg/130482.html
- https://www.sxxdckj.com/cms/a/Linux-kernel-zi-yuan-guan-li-cuo-wu-lou-dong-CNVD-2024-39361.html
- https://vulners.com/cnnvd/CNNVD-202408-2503
- https://cve.imfht.com/detail/CVE-2023-4622
- https://www.h3c.com/cn/d_201905/1178856_30003_0.htm
- https://www.dptech.com/index.php?m=content&c=index&a=show&catid=75&id=3762
- https://www.knowsafe.com/ti/info/0/993331
- https://avd.aliyun.com/detail?id=AVD-2021-4028
- https://www.cnvd.org.cn/patchInfo/show/234262
