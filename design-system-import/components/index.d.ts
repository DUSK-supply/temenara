/** Temenara components v1.0.0. window.Temenara */
export type IconName = string;
export interface IconProps { name: IconName; size?: 16|20|24|32; label?: string; }
export interface ButtonProps { variant?: "primary"|"secondary"|"tertiary"|"text"; size?: "sm"|"md"|"lg"; icon?: IconName; loading?: boolean; loadingLabel?: string; disabled?: boolean; onClick?: () => void; children: string; }
export interface IconButtonProps { icon: IconName; label: string; disabled?: boolean; onClick?: () => void; }
export interface TextFieldProps { label: string; helper?: string; error?: string; optional?: boolean; maxLength?: number; placeholder?: string; defaultValue?: string; readOnly?: boolean; disabled?: boolean; inputMode?: string; autoComplete?: string; }
export interface ClientCodeFieldProps { label?: string; defaultValue?: string; }
export interface CheckboxProps { label: string; defaultChecked?: boolean; indeterminate?: boolean; disabled?: boolean; }
export interface SwitchProps { label: string; defaultOn?: boolean; status?: [on: string, off: string]; disabled?: boolean; }
export interface SegmentedControlProps { label: string; options: string[]; defaultValue?: string; }
export interface TabsProps { label: string; tabs: string[]; panels?: React.ReactNode[]; }
export interface BadgeProps { tone?: "neutral"|"accent"|"success"|"caution"|"info"|"risk"; icon?: IconName; children: string; }
export interface CardProps { variant?: "flat"|"tint"|"inverse"; interactive?: boolean; children: React.ReactNode; }
export interface StatBlockProps { label: string; value: string; detail?: string; }
export interface InlineAlertProps { tone?: "info"|"caution"|"success"; title?: string; children: React.ReactNode; }
export interface ApprovalCardProps { title: string; effect: string; approveLabel?: string; doneLabel?: string; pendingLabel?: string; reversible?: boolean; state?: "pending"|"done"|"declined"; }
export interface RiskStopProps { title?: string; children?: React.ReactNode; }
export interface ReadyRowProps { title: string; meta: string; amount?: string; icon?: IconName; action?: string; }
export interface ReadinessProps { label: string; done: number; total: number; items?: [string, boolean][]; }
export interface TableProps { caption: string; dense?: boolean; columns: {key:string;label:string;num?:boolean;sort?:"ascending"|"descending"}[]; rows: Record<string, React.ReactNode>[]; }
export interface ToastProps { icon?: IconName; action?: string; children: string; }
export interface EmptyStateProps { title: string; icon?: IconName; action?: string; children: string; }
export interface LogoRevealProps { size?: number; wordmark?: boolean; replay?: boolean; }
export interface LoaderProps { label?: string; size?: number; }
export interface SuccessMarkProps { children?: string; replay?: boolean; }
export interface RevealProps { children: React.ReactNode; }
