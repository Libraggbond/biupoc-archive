---
title: ZYCOO CooVox Series IP Phone System /login 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: ''
product: ZYCOO CooVox Series IP Phone System
published: '2025-10-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ulqln89TF_0ENsWatT_nw6Vr_ikkApcvd0JxdOW_mHsUXQpNFQaObCMGgm-O83h-h2N4bHYWk9RpBn_dTTU_Xlc_DcUbhulMJKXIM8HxiOG93GDZnrPLgR4
references:
- https://helpcenter.zycoo.com/portal/en/kb/articles/find-out-password-in-ssh-console
- https://www.businesscom.cz/images_obsah/zycoo/coovox-series-ippbx-admin-user-manual.pdf
- https://www.sipmaxhk.com/wp-content/uploads/2020/10/CooVox-Series-IPPBX-System-Admin-User-Manual-v3.2.0.pdf
- https://www.facebook.com/iptelephony/posts/how-to-change-default-ssh-password-of-zycoo-phone-system-1-login-to-your-pbx-via/469378466497566/
- https://www.discoverytelecom.eu/upload/iblock/b9c/CooVox%20Series%20User%20Manual%20(Admin)_v1.0.pdf
- https://www.voipon.co.uk/documents/zyco-u50-quick-install.pdf
- https://sysnetcenter.com/documents/CooVox-U100%20V2_QIG.pdf
- https://www.voipexperts.com.ar/images/CooVox/u20/CooVox-U20-Manual-del-Administrador.pdf
- https://www.voipon.co.uk/documents/CooVox_U50_V2_QIG.pdf
- https://helpcenter.zycoo.com/portal/en/kb/articles/v3-zycoo-ippbx-ssh
---

# ZYCOO CooVox Series IP Phone System /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ulqln89TF_0ENsWatT_nw6Vr_ikkApcvd0JxdOW_mHsUXQpNFQaObCMGgm-O83h-h2N4bHYWk9RpBn_dTTU_Xlc_DcUbhulMJKXIM8HxiOG93GDZnrPLgR4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：ZYCOO CooVox Series IP Phone System
- **收录日期**：2025-10-10
- **PoC 状态**：Not yet public

## 描述

ZYCOO&nbsp;CooVox&nbsp;T系列是面向中小企业的统一通信系统。不仅具有完整的&nbsp;PABX&nbsp;功能，如来电显示、自动应答，还具有IP&nbsp;PBX的高级功能，如远程分机、IVR、通话录音、电话会议等。该系统web管理端存在默认管理账户admin/admin。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能，如启动ssh进行远程连接。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://helpcenter.zycoo.com/portal/en/kb/articles/find-out-password-in-ssh-console
- https://www.businesscom.cz/images_obsah/zycoo/coovox-series-ippbx-admin-user-manual.pdf
- https://www.sipmaxhk.com/wp-content/uploads/2020/10/CooVox-Series-IPPBX-System-Admin-User-Manual-v3.2.0.pdf
- https://www.facebook.com/iptelephony/posts/how-to-change-default-ssh-password-of-zycoo-phone-system-1-login-to-your-pbx-via/469378466497566/
- https://www.discoverytelecom.eu/upload/iblock/b9c/CooVox%20Series%20User%20Manual%20(Admin)_v1.0.pdf
- https://www.voipon.co.uk/documents/zyco-u50-quick-install.pdf
- https://sysnetcenter.com/documents/CooVox-U100%20V2_QIG.pdf
- https://www.voipexperts.com.ar/images/CooVox/u20/CooVox-U20-Manual-del-Administrador.pdf
- https://www.voipon.co.uk/documents/CooVox_U50_V2_QIG.pdf
- https://helpcenter.zycoo.com/portal/en/kb/articles/v3-zycoo-ippbx-ssh
