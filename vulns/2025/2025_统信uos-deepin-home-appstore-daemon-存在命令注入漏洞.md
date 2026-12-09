---
title: 统信UOS deepin-home-appstore-daemon 存在命令注入漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: 统信UOS
published: '2025-07-21 17:28:44'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/5NGNQb1iKf-vfSoPTH1oMEqMDpds-AgTXgYOohVMI_GYMtUTAbZouI6o70Pj8JfchjCYyMh04lfbjR1yViBOzSK2TUwN0NcT_1rJvaL03i8gJlWaE1y7rW4
references:
- http://www.nic.bjchyedu.cn/xxaq/aqtg/202404/P020240416555032924698.xlsx
- https://pro-store-packages.uniontech.com/appstore/pool/appstore/d/deepin-home-appstore-daemon/deepin-home-appstore-daemon_7.7.2.0005-1_amd64.deb
- https://ecology.chinauos.com/adaptidentification/knowledge/index.html?status=con2&type1=%E5%BA%94%E7%94%A8%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98&type2=%E5%85%B6%E4%BB%96%E5%BA%94%E7%94%A8%E9%97%AE%E9%A2%98&num=006718
- https://ecology.chinauos.com/adaptidentification/knowledge/index.html?status=con2&type1=%E5%BA%94%E7%94%A8%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98&type2=%E5%85%B6%E4%BB%96%E5%BA%94%E7%94%A8%E9%97%AE%E9%A2%98&num=007193
- https://github.com/linuxdeepin/developer-center/issues/10968
---

# 统信UOS deepin-home-appstore-daemon 存在命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/5NGNQb1iKf-vfSoPTH1oMEqMDpds-AgTXgYOohVMI_GYMtUTAbZouI6o70Pj8JfchjCYyMh04lfbjR1yViBOzSK2TUwN0NcT_1rJvaL03i8gJlWaE1y7rW4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：统信UOS
- **收录日期**：2025-07-21 17:28:44
- **PoC 状态**：Not yet public

## 描述

桌面专业版V20 deepin-home-appstore-daemon 存在命令注入漏洞，如果被攻击者利用可能导致未经授权的命令执行。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://www.nic.bjchyedu.cn/xxaq/aqtg/202404/P020240416555032924698.xlsx
- https://pro-store-packages.uniontech.com/appstore/pool/appstore/d/deepin-home-appstore-daemon/deepin-home-appstore-daemon_7.7.2.0005-1_amd64.deb
- https://ecology.chinauos.com/adaptidentification/knowledge/index.html?status=con2&type1=%E5%BA%94%E7%94%A8%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98&type2=%E5%85%B6%E4%BB%96%E5%BA%94%E7%94%A8%E9%97%AE%E9%A2%98&num=006718
- https://ecology.chinauos.com/adaptidentification/knowledge/index.html?status=con2&type1=%E5%BA%94%E7%94%A8%E5%B8%B8%E8%A7%81%E9%97%AE%E9%A2%98&type2=%E5%85%B6%E4%BB%96%E5%BA%94%E7%94%A8%E9%97%AE%E9%A2%98&num=007193
- https://github.com/linuxdeepin/developer-center/issues/10968
